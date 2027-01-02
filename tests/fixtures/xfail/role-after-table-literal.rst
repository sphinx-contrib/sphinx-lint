.. expect: role-after-table-literal.rst:7: role use a single backtick, double backtick found.
.. expect: role-after-table-literal.rst:9: role missing (escaped) space after role: ':func:`repr`s'

+--------------------+---------------------+
| Example::          | Example\::          |
|                    |                     |
|   :func:`print`s   |   :func:``len``     |
|                    |                     |
| :func:`repr`s      |                     |
+--------------------+---------------------+
