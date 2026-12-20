"""Verify and optionally export paired replay inputs using local Git objects."""

import argparse
import hashlib
import os
import subprocess
import tempfile
import tomllib
from pathlib import Path


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(message)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path, help="controller clone with both replay commits")
    parser.add_argument("fixtures", type=Path, help="fixtures directory from its packaging branch")
    parser.add_argument("case", help="case ID from manifest.toml")
    parser.add_argument("--output", type=Path, help="new controller directory in an existing parent")
    args = parser.parse_args()
    with Path(__file__).with_name("manifest.toml").open("rb") as file:
        manifest = tomllib.load(file)

    require(args.case in manifest["cases"], f"Unknown case: {args.case}")
    case = manifest["cases"][args.case]
    pins = manifest["replay"]
    arms = {arm: pins[arm] for arm in ("baseline", "guidance")}
    policy = set(pins["policy_paths"])
    patches = {}
    for kind in ("seed", "review"):
        patch = (args.fixtures / f"{args.case}.{kind}.patch.txt").read_bytes()
        require(hashlib.sha256(patch).hexdigest() == case[f"{kind}_sha256"], f"Unexpected {kind} patch digest")
        patches[kind] = patch

    def git(*arguments: str, index: Path | None = None, data: bytes | None = None) -> bytes:
        env = os.environ.copy()
        if index is not None:
            env["GIT_INDEX_FILE"] = str(index)
        return subprocess.run(
            ["git", "-C", str(args.repo), *arguments], env=env, input=data, stdout=subprocess.PIPE, check=True
        ).stdout

    def paths(old: str, new: str) -> set[str]:
        result = git("diff", "--no-ext-diff", "--no-renames", "--name-only", "-z", old, new)
        return set(result.decode().rstrip("\0").split("\0")) if result else set()

    require(
        git("rev-parse", f"{arms['guidance']}^").decode().strip() == arms["baseline"],
        "The baseline must be the parent of the guidance commit",
    )
    require(paths(*arms.values()) == policy, "Unexpected difference between the replay pins")

    seed_paths = {case["path"], *case.get("seed_context", [])}
    with tempfile.TemporaryDirectory(prefix="osac-replay-index-") as temporary:
        indexes = {arm: Path(temporary, arm) for arm in arms}
        seeded, reviewed = {}, {}
        for arm, revision in arms.items():
            index = indexes[arm]
            git("read-tree", revision, index=index)
            for kind, trees in (("seed", seeded), ("review", reviewed)):
                git("apply", "--cached", "--unidiff-zero", "-", index=index, data=patches[kind])
                trees[arm] = git("write-tree", index=index).decode().strip()
            require(paths(revision, seeded[arm]) == seed_paths, f"Unexpected seed paths in {arm}")
            require(paths(seeded[arm], reviewed[arm]) == {case["path"]}, f"Unexpected review paths in {arm}")
        for trees in (seeded, reviewed):
            require(paths(*trees.values()) == policy, "The arms differ outside the policy files")

        if args.output is not None:
            output = args.output.resolve()
            require(not output.exists(), f"Output already exists: {output}")
            with tempfile.TemporaryDirectory(prefix=".osac-replay-", dir=output.parent) as staging:
                package = Path(staging, "inputs")
                package.mkdir()
                for arm, tree in seeded.items():
                    index = indexes[arm]
                    git("read-tree", tree, index=index)
                    git("checkout-index", "--all", f"--prefix={package / arm}/", index=index)
                (package / "review.diff").write_bytes(patches["review"])
                package.rename(output)

    for arm in arms:
        print(f"{args.case} {arm} seed_tree={seeded[arm]} review_tree={reviewed[arm]}")
    print("Verified patch digests, affected paths, and policy-only differences")


if __name__ == "__main__":
    main()
