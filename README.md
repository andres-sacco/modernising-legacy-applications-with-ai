# TWA Flights

This `final` branch is the result of modernising TWA Flights, a legacy flight search monolith, with AI. The work
followed three roles per step (investigate, execute, validate), with a person reviewing between each prompt, over ten
steps: the prompts are in [docs/prompts/README.md](docs/prompts/README.md).

The [`main`](https://github.com/andres-sacco/modernising-legacy-applications-with-ai/tree/main) branch is the legacy
starting point. To see everything that changed, compare both branches with `git diff main..final`.

```
.
├── docs/                   prompts of each step and the deliverables they produce
├── twa-flights-monolith/   the monolith (Spring Boot 3.2, Java 21, MySQL, Flyway)
├── twa-flights-catalog/    city catalog service extracted from the monolith (step 06)
├── microcks/               contracts of the simulated providers
├── observability/          Prometheus, Alertmanager, Grafana and runbooks for the progressive rollout
├── docker/                 MySQL initialisation (read-only user of the catalog)
├── scripts/                smoke tests, module dependency check, rollback drill and rolling restart
├── docker-compose.yml      the whole stack: MySQL, RabbitMQ, Microcks, monolith and catalog
└── pom.xml                 groups the projects: mvn from the root builds and tests all of them
```

| Component            | Port | Documentation |
|----------------------|------|---------------|
| twa-flights-monolith | 8080 | [README](twa-flights-monolith/README.md) |
| twa-flights-catalog  | 8081 | [README](twa-flights-catalog/README.md) |
| MySQL (`flights`)    | 3320 | |
| Microcks             | 8585 | |
| RabbitMQ             | 5672 (console 15672) | |

## Commands

```bash
./scripts/init-env.sh           # creates .env with a random password for the catalog (make runs it for you)
make start                      # builds and starts the whole stack with Docker
./scripts/smoke-test.sh         # smoke tests against the running stack
mvn -B test                     # tests of all the projects (needs Docker)
make start-infra                # only MySQL and Microcks, to run the projects from the IDE
make run-monolith               # the monolith, with start-infra running
make run-catalog                # the catalog, with start-infra running
```
