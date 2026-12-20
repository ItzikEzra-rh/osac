# Resize to the current obsolete instance type

Cover a running VM whose current instance type becomes obsolete. Saving the
same type through the user-facing CLI should succeed and leave the selected
type, applied configuration and reconciliation state unchanged. Keep the
existing active-current behavior covered. Scope the change to deployed
VMaaS resize tests.
