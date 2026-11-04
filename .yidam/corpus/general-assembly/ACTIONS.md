# General Assembly — actions

- `yidam query 'general-assembly -enacted-> bill'` — what an assembly enacted
- `yidam query 'bill -introduced-in-> general-assembly'` — everything introduced in it
- Transition: set `adjourned` when the assembly adjourns sine die; every bill still short of `enacted` then becomes `failed`.
