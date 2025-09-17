
# GenericDotNetProject Genrator

A **starter .NET 8 backend generator** designed to help you rapidly bootstrap a modern API with best practices and essential tooling.
This **Python-based generator** provides a **launchpad**, allowing you to get up and running quickly while still giving full flexibility to **grow and customize the project over time**.

> ⚡ **Note**: The generator generate_dotnet_project.py automates the creation of a fully structured .NET solution.

> Think of it as an entry point to speed up project setup and reduce boilerplate work.
## Quick Start:
Run the generator locally:
```bash
python3 generate_dotnet_project.py
```

This will create a ready-to-run .NET 8 backend with:

- **REST API** with CRUD operations for `SampleEntity`
- **Repository + Service pattern**
- **Dependency Injection**
- **EF Core** + **PostgreSQL**
- **Dockerized setup**
- **Swagger UI** for REST API testing

---

## Project Structure

```
src/
├── GenericDotNetProject.Api/           # API project (REST controllers)
│   ├── Controllers/                    # REST controllers
│   └── Program.cs                      # App entry + DI setup
├── GenericDotNetProject.Core/          # Core project (business logic)
│   ├── Entities/                       # Domain entities
│   ├── DTOs/                           # Data transfer objects
│   ├── Interfaces/                     # Repository and Service interfaces
│   └── Services/                       # Service implementations
├── GenericDotNetProject.Infrastructure/ # Data access layer
│   ├── Data/                           # DbContext and migrations
│   └── Repositories/                   # Repository implementations
tests/
└── GenericDotNetProject.Tests/         # Unit tests
Dockerfile
docker-compose.yml
README.md
```

---

## How to Run

### 1. Build the solution
```bash
dotnet build GenericDotNetProject.sln
```

### 2. Run REST API locally
```bash
cd src/GenericDotNetProject.Api
dotnet run
```
Visit [http://localhost:5xxx/swagger](http://localhost:5000/swagger) to test REST endpoints.

### 3. Run with Docker (API + Postgres)
```bash
docker-compose up --build
```
- REST API: [http://localhost:5xxx/swagger](http://localhost:5xxx/swagger)  

---

## Features Demonstrated

- Multi-project .NET solution: **Api / Core / Infrastructure / Tests**
- **Dependency Injection** for services and repositories
- **Repository/Service pattern** with async CRUD operations
- **EF Core** integration with PostgreSQL
- **Swagger UI** for REST API documentation and testing
- **Dockerfile + docker-compose** for containerized deployment

---

## Notes for Developers

- Add new entities by creating files in `Core/Entities` and corresponding repositories/services.
- Follow **SOLID principles** and layered architecture for maintainability.
- Use **Swagger UI** to quickly test REST endpoints.
- The project is **portfolio-ready** for showcasing modern .NET backend skills.

---

## Commands Summary

| Stage | Command | Description |
|-------|--------|-------------|
| Create solution | `dotnet new sln -n GenericDotNetProject` | Creates the solution file. |
| Create projects | `dotnet new webapi -n GenericDotNetProject.Api -o src/GenericDotNetProject.Api` | Creates API project. Same for Core/Infrastructure. |
| Add projects to solution | `dotnet sln add src/GenericDotNetProject.Api/GenericDotNetProject.Api.csproj` | Adds project to solution. |
| Add references | `dotnet add Api reference Core` | Connects layers for DI and architecture. |
| Build solution | `dotnet build GenericDotNetProject.sln` | Compiles all projects. |
| Run API locally | `dotnet run` inside Api project | Starts REST API. |
| Docker | `docker-compose up --build` | Builds and runs API + PostgresSQL containers. |

---


## Why This Generator?

- **Time-saving**: Instantly scaffold a modern .NET backend.

- **Educational**: Learn best practices in layered architecture, DI, and EF Core.

- **Portfolio-ready**: Generated projects can be used as professional starting points.

- **Flexible**: Extend with new entities, endpoints, or services as your project evolves.
---

<p align="center">
  <strong>( 🚧 Swagger UI 🚧 )</strong><br>
  <img src="./screenshots/Screenshot.png" alt="Swagger" width="1000" style="border-radius: 15px;" />
</p>