# {short title, representative of solved problem and found solution}

## Context and Problem Statement

We need to find a way to store files in a blob format.

## Considered Options

* postgresql
    - can be self hosted (no money required)
    - devs (us) are familiar with it
    - not optimized for larger binary blobs (our use case)
    - might require chunking for data larger than few Mbs
* azure blob storage
    - paid, but does have an emulator that replicates most functionalities (azurite)
    - native document support
    - can work as cloud drive with files accessible via link (no need to implement GET methods on our side)
    - some familiarity (I, Bartek, worked with it on another project)
    - Python SDK
* clouflare cdn
    - paid, but does have a free-plan
    - might be a little too complex for our use case
* bunny.net
    - paid
    - no Python SDK abstraction, communication via pure HTTP requests
    - cheap and seems like a good option for published and monetized projects


## Decision Outcome

Chosen option: azure blob storage implemented using azurite. Worked with it on another project and didnt have any issues. Swapping for official Azure Blob Storage looks easy if we ever want to scale.

### Consequences

* Very Good, IT'S FREE
* Good, Python support via SDK
* Bad, another service to orchestrate