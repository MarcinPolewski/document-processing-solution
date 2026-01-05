FROM: https://github.com/adr/madr/blob/4.0.0/template/adr-template-minimal.md?plain=1

# E2E Testing via HTTP Requests to Running Application

## Context and Problem Statement

The document processing system consists of multiple microservices that need to work together seamlessly. We need to ensure that the complete user flows work correctly from end to end. The question is: how should we structure our end-to-end tests to provide confidence in the system while maintaining test reliability and development velocity? Should we test against running services using actual HTTP requests, use mock clients, or employ in-memory test doubles?

## Considered Options

* **HTTP Requests to Running Application** - Tests make real HTTP requests to actual running services
* **Mock Client Testing** - Tests use mocked HTTP clients that simulate service responses
* **In-Memory Test Doubles** - Tests replace external dependencies with in-memory implementations
* **Hybrid Approach** - Combination of real services for critical paths and mocks for external dependencies

## Decision Outcome

Chosen option: "**HTTP Requests to Running Application**", because it provides the highest confidence that the system works as expected in a production-like environment and catches integration issues that mocks might miss.

### Consequences

* Good, because tests verify the actual HTTP communication between services
* Good, because tests catch real networking, serialization, and protocol issues
* Good, because tests validate that service configurations and deployments work correctly
* Good, because tests provide high confidence in the complete user journey
* Good, because tests can catch issues with authentication flows, CSRF protection, and middleware
* Bad, because tests are slower to execute compared to mocked alternatives
* Bad, because tests require infrastructure setup (running services, databases) before execution
* Bad, because tests may be more flaky due to external dependencies and timing issues
* Bad, because debugging failures can be more complex due to multiple moving parts
* Bad, because tests consume more resources (CPU, memory, network) during execution