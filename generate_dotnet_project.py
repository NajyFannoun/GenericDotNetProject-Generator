import os
import json
import subprocess
from pathlib import Path

# -------------------------------
# Configuration
# -------------------------------
SOLUTION_NAME = "GenericDotNetProject"
SRC_DIR = Path("src")
TESTS_DIR = Path("tests")
APPSETTINGS_PATH = Path("src/GenericDotNetProject.Api/appsettings.json")

PROJECTS = {
    "Api": "webapi",
    "Core": "classlib",
    "Infrastructure": "classlib",
}

FOLDERS = {
    "Api": ["Controllers", "Properties"],
    "Core": ["Entities", "DTOs", "Interfaces", "Services"],
    "Infrastructure": ["Data/Migrations", "Repositories", "Configurations"],
    "Tests": []
}

# -------------------------------
# Utility Functions
# -------------------------------
def run(cmd, desc=""):
    print(f"\n🛠 {desc}" if desc else f"\n→ Running: {cmd}")
    subprocess.run(cmd, shell=True, check=True)

def write_file(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + "\n")
    print(f"✔ Created {path}")

# -------------------------------
# Step 1: Create solution and projects
# -------------------------------
def create_solution_and_projects():
    run(f"dotnet new sln -n {SOLUTION_NAME}", "Creating solution")
    SRC_DIR.mkdir(exist_ok=True)

    for proj_name, template in PROJECTS.items():
        proj_dir = SRC_DIR / f"{SOLUTION_NAME}.{proj_name}"
        run(f"dotnet new {template} -n {SOLUTION_NAME}.{proj_name} -o {proj_dir}", f"Creating {proj_name} project")
        run(f"dotnet sln add {proj_dir}/{SOLUTION_NAME}.{proj_name}.csproj", f"Adding {proj_name} to solution")

# -------------------------------
# Step 2: Add project references
# -------------------------------
def add_project_references():
    run(f"dotnet add {SRC_DIR}/{SOLUTION_NAME}.Api/{SOLUTION_NAME}.Api.csproj reference "
        f"{SRC_DIR}/{SOLUTION_NAME}.Core/{SOLUTION_NAME}.Core.csproj", "Adding Core reference to Api")
    run(f"dotnet add {SRC_DIR}/{SOLUTION_NAME}.Api/{SOLUTION_NAME}.Api.csproj reference "
        f"{SRC_DIR}/{SOLUTION_NAME}.Infrastructure/{SOLUTION_NAME}.Infrastructure.csproj", "Adding Infrastructure reference to Api")
    run(f"dotnet add {SRC_DIR}/{SOLUTION_NAME}.Infrastructure/{SOLUTION_NAME}.Infrastructure.csproj reference "
        f"{SRC_DIR}/{SOLUTION_NAME}.Core/{SOLUTION_NAME}.Core.csproj", "Adding Core reference to Infrastructure")

# -------------------------------
# Step 3: Create folder structure
# -------------------------------
def create_folders():
    for proj, folders in FOLDERS.items():
        base = TESTS_DIR / f"{SOLUTION_NAME}.Tests" if proj == "Tests" else SRC_DIR / f"{SOLUTION_NAME}.{proj}"
        for folder in folders:
            path = base / folder
            path.mkdir(parents=True, exist_ok=True)
            print(f"📂 Created folder {path}")

# -------------------------------
# Step 4: Add required NuGet packages
# -------------------------------
def add_nuget_packages():
    # EF Core for PostgreSQL
    run(f"dotnet add {SRC_DIR}/{SOLUTION_NAME}.Infrastructure/{SOLUTION_NAME}.Infrastructure.csproj package Microsoft.EntityFrameworkCore", "Adding EF Core")
    run(f"dotnet add {SRC_DIR}/{SOLUTION_NAME}.Infrastructure/{SOLUTION_NAME}.Infrastructure.csproj package Npgsql.EntityFrameworkCore.PostgreSQL", "Adding PostgreSQL provider")
    # EF Core Design package (for migrations, needed in Api project)
    run(f"dotnet add {SRC_DIR}/{SOLUTION_NAME}.Api/{SOLUTION_NAME}.Api.csproj package Microsoft.EntityFrameworkCore.Design", "Adding EF Core Design to Api")

# -------------------------------
# Step 5: Create template files
# -------------------------------
def create_templates():
    # Sample Entity
    write_file(SRC_DIR / f"{SOLUTION_NAME}.Core/Entities/SampleEntity.cs", f"""
    namespace {SOLUTION_NAME}.Core.Entities
    {{
        public class SampleEntity
        {{
            public int Id {{ get; set; }}
            public required string Name {{ get; set; }}
        }}
    }}
    """)

    # Repository Interface
    write_file(SRC_DIR / f"{SOLUTION_NAME}.Core/Interfaces/IRepository.cs", f"""
    using System.Collections.Generic;
    using System.Threading.Tasks;

    namespace {SOLUTION_NAME}.Core.Interfaces
    {{
        public interface IRepository<T> where T : class
        {{
            Task<IEnumerable<T>> GetAllAsync();
            Task<T?> GetAsync(int id);
            Task<T> AddAsync(T entity);
        }}
    }}
    """)

    # Service Interface
    write_file(SRC_DIR / f"{SOLUTION_NAME}.Core/Interfaces/IService.cs", f"""
    using System.Collections.Generic;
    using System.Threading.Tasks;

    namespace {SOLUTION_NAME}.Core.Interfaces
    {{
        public interface IService<T> where T : class
        {{
            Task<IEnumerable<T>> GetAllAsync();
            Task<T?> GetAsync(int id);
            Task<T> CreateAsync(T entity);
        }}
    }}
    """)

    # EF Core DbContext
    write_file(SRC_DIR / f"{SOLUTION_NAME}.Infrastructure/Data/AppDbContext.cs", f"""
    using Microsoft.EntityFrameworkCore;
    using {SOLUTION_NAME}.Core.Entities;

    namespace {SOLUTION_NAME}.Infrastructure.Data
    {{
        public class AppDbContext : DbContext
        {{
            public AppDbContext(DbContextOptions<AppDbContext> options) : base(options) {{ }}

            public DbSet<SampleEntity> Samples {{ get; set; }}
        }}
    }}
    """)

    # Repository Implementation
    write_file(SRC_DIR / f"{SOLUTION_NAME}.Infrastructure/Repositories/SampleRepository.cs", f"""
    using {SOLUTION_NAME}.Core.Entities;
    using {SOLUTION_NAME}.Core.Interfaces;
    using {SOLUTION_NAME}.Infrastructure.Data;
    using Microsoft.EntityFrameworkCore;
    using System.Collections.Generic;
    using System.Threading.Tasks;

    namespace {SOLUTION_NAME}.Infrastructure.Repositories
    {{
        public class SampleRepository : IRepository<SampleEntity>
        {{
            private readonly AppDbContext _context;
            public SampleRepository(AppDbContext context) => _context = context;

            public async Task<SampleEntity> AddAsync(SampleEntity entity)
            {{
                _context.Samples.Add(entity);
                await _context.SaveChangesAsync();
                return entity;
            }}

            public async Task<SampleEntity?> GetAsync(int id) => await _context.Samples.FindAsync(id);

            public async Task<IEnumerable<SampleEntity>> GetAllAsync() => await _context.Samples.ToListAsync();
        }}
    }}
    """)

    # Service Implementation
    write_file(SRC_DIR / f"{SOLUTION_NAME}.Core/Services/SampleService.cs", f"""
    using {SOLUTION_NAME}.Core.Entities;
    using {SOLUTION_NAME}.Core.Interfaces;
    using System.Collections.Generic;
    using System.Threading.Tasks;

    namespace {SOLUTION_NAME}.Core.Services
    {{
        public class SampleService : IService<SampleEntity>
        {{
            private readonly IRepository<SampleEntity> _repository;
            public SampleService(IRepository<SampleEntity> repository) => _repository = repository;

            public Task<SampleEntity> CreateAsync(SampleEntity entity) => _repository.AddAsync(entity);
            public Task<IEnumerable<SampleEntity>> GetAllAsync() => _repository.GetAllAsync();
            public Task<SampleEntity?> GetAsync(int id) => _repository.GetAsync(id);
        }}
    }}
    """)

    # REST Controller
    write_file(SRC_DIR / f"{SOLUTION_NAME}.Api/Controllers/SampleController.cs", f"""
    using {SOLUTION_NAME}.Core.Entities;
    using {SOLUTION_NAME}.Core.Interfaces;
    using Microsoft.AspNetCore.Mvc;
    using System.Threading.Tasks;

    namespace {SOLUTION_NAME}.Api.Controllers
    {{
        [ApiController]
        [Route("api/[controller]")]
        public class SampleController : ControllerBase
        {{
            private readonly IService<SampleEntity> _service;
            public SampleController(IService<SampleEntity> service) => _service = service;

            [HttpGet]
            public async Task<IActionResult> GetAll() => Ok(await _service.GetAllAsync());

            [HttpGet("{{id}}")]
            public async Task<IActionResult> Get(int id)
            {{
                var entity = await _service.GetAsync(id);
                return entity == null ? NotFound() : Ok(entity);
            }}

            [HttpPost]
            public async Task<IActionResult> Create([FromBody] SampleEntity entity)
            {{
                var created = await _service.CreateAsync(entity);
                return CreatedAtAction(nameof(Get), new {{ id = created.Id }}, created);
            }}
        }}
    }}
    """)

    # Program.cs
    program_cs_content = f"""
    using {SOLUTION_NAME}.Core.Entities;
    using {SOLUTION_NAME}.Core.Interfaces;
    using {SOLUTION_NAME}.Core.Services;
    using {SOLUTION_NAME}.Infrastructure.Data;
    using {SOLUTION_NAME}.Infrastructure.Repositories;
    using Microsoft.EntityFrameworkCore;

    var builder = WebApplication.CreateBuilder(args);

    // Register DbContext with PostgreSQL
    builder.Services.AddDbContext<AppDbContext>(options =>
        options.UseNpgsql(builder.Configuration.GetConnectionString("PostgresDb")));

    // Register repositories and services
    builder.Services.AddScoped<IRepository<SampleEntity>, SampleRepository>();
    builder.Services.AddScoped<IService<SampleEntity>, SampleService>();

    // Add controllers & Swagger
    builder.Services.AddControllers();
    builder.Services.AddEndpointsApiExplorer();
    builder.Services.AddSwaggerGen();

    var app = builder.Build();

    // Configure middleware
    app.UseSwagger();
    app.UseSwaggerUI();

    app.UseHttpsRedirection();
    app.MapControllers();

    app.Run();
    """
    write_file(SRC_DIR / f"{SOLUTION_NAME}.Api/Program.cs", program_cs_content)


    # Dockerfile
    write_file(Path("Dockerfile"), f"""
    FROM mcr.microsoft.com/dotnet/aspnet:8.0 AS base
    WORKDIR /app
    EXPOSE 80

    FROM mcr.microsoft.com/dotnet/sdk:8.0 AS build
    WORKDIR /src
    COPY . .
    RUN dotnet restore {SOLUTION_NAME}.sln
    RUN dotnet publish src/{SOLUTION_NAME}.Api/{SOLUTION_NAME}.Api.csproj -c Release -o /app/publish

    FROM base AS final
    WORKDIR /app
    COPY --from=build /app/publish .
    ENTRYPOINT ["dotnet", "{SOLUTION_NAME}.Api.dll"]
    """)

    # docker-compose.yml
    write_file(Path("docker-compose.yml"), f"""
        version: '3.8'
        services:
        api:
            build: .
            ports:
            - "5000:80"
            environment:
            - ConnectionStrings__PostgresDb=Host=db;Port=5432;Database=genericdotnetdb;Username=postgres;Password=secret
            depends_on:
            - db

        db:
            image: postgres:16
            environment:
            POSTGRES_DB: genericdotnetdb
            POSTGRES_USER: postgres
            POSTGRES_PASSWORD: secret
            ports:
            - "5432:5432"
            volumes:
            - postgres-data:/var/lib/postgresql/data

        volumes:
        postgres-data:

    """)


import json

# -------------------------------
# Step 6: Add/Update appsettings.json with PostgreSQL connection string
# -------------------------------
def ensure_postgres_docker():
    """
    Ensure Docker is installed and Postgres is running.
    """
    # Check if Docker exists
    try:
        subprocess.run(["docker", "--version"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except subprocess.CalledProcessError:
        print("❌ Docker is not installed or not available in PATH. Please install Docker.")
        return False
    except FileNotFoundError:
        print("❌ Docker not found. Please install Docker first.")
        return False

    # Check if a Postgres container is already running
    result = subprocess.run(
        ["docker", "ps", "--filter", "name=genericdotnet-postgres", "--format", "{{.Names}}"],
        capture_output=True, text=True
    )
    if "genericdotnet-postgres" in result.stdout:
        print("✅ Postgres container already running.")
        return True

    # If not running, start a new container
    print("🚀 Starting new Postgres container...")
    subprocess.run([
        "docker", "run", "-d",
        "--name", "genericdotnet-postgres",
        "-e", "POSTGRES_USER=postgres",
        "-e", "POSTGRES_PASSWORD=secret",
        "-e", "POSTGRES_DB=genericdotnetproject",
        "-p", "5432:5432",
        "postgres:15"
    ], check=True)
    print("✅ Postgres container started.")
    return True

def update_appsettings():
    """
    Update appsettings.json with Postgres connection string.
    """
    connection_string = "Host=localhost;Port=5432;Database=genericdotnetproject;Username=postgres;Password=secret"

    if APPSETTINGS_PATH.exists():
        with open(APPSETTINGS_PATH, "r") as f:
            try:
                config = json.load(f)
            except json.JSONDecodeError:
                print("⚠️ Invalid JSON in appsettings.json, overwriting...")
                config = {}
    else:
        config = {}

    # Add or update connection string
    config["ConnectionStrings"] = {
        "PostgresDb": connection_string
    }

    # Ensure Logging + AllowedHosts still exist
    if "Logging" not in config:
        config["Logging"] = {
            "LogLevel": {
                "Default": "Information",
                "Microsoft.AspNetCore": "Warning"
            }
        }
    if "AllowedHosts" not in config:
        config["AllowedHosts"] = "*"

    # Write back
    with open(APPSETTINGS_PATH, "w") as f:
        json.dump(config, f, indent=2)

    print(f"✅ Updated {APPSETTINGS_PATH} with Postgres connection string.")


# -------------------------------
# Step 7: Run EF Core migrations
# -------------------------------

def wait_for_postgres(host="localhost", port=5432, retries=10, delay=3):
    for i in range(retries):
        try:
            result = subprocess.run(
                ["pg_isready", "-h", host, "-p", str(port)],
                capture_output=True, text=True
            )
            if result.returncode == 0:
                print("✅ Postgres is ready")
                return True
        except FileNotFoundError:
            # fallback if pg_isready is not installed
            print("⚠️ pg_isready not found, skipping check")
            return True

        print(f"⏳ Waiting for Postgres... ({i+1}/{retries})")
        time.sleep(delay)
    raise RuntimeError("❌ Postgres did not become ready in time")


def run_ef_migrations():

       # make sure DB is ready
    wait_for_postgres()
    
    infra_proj = "src/GenericDotNetProject.Infrastructure"
    api_proj = "src/GenericDotNetProject.Api"
    migrations_dir = Path(infra_proj) / "Data" / "Migrations"

    try:
        # Ensure dotnet-ef tool is available
        subprocess.run(["dotnet", "tool", "install", "--global", "dotnet-ef"], check=False)
        os.environ["PATH"] += os.pathsep + os.path.expanduser("~/.dotnet/tools")

        # If no migrations exist, create the initial one
        if not migrations_dir.exists() or not any(migrations_dir.iterdir()):
            print("📦 No migrations found, creating InitialCreate...")
            subprocess.run([
                "dotnet", "ef", "migrations", "add", "InitialCreate",
                "--project", infra_proj,
                "--startup-project", api_proj
            ], check=True)

        # Apply migrations
        print("🚀 Applying EF Core migrations...")
        subprocess.run([
            "dotnet", "ef", "database", "update",
            "--project", infra_proj,
            "--startup-project", api_proj
        ], check=True)

        print("✅ EF Core migrations applied successfully.")

    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to run EF migrations: {e}")
# -------------------------------
# Main
# -------------------------------
def main():
    create_solution_and_projects()
    add_project_references()
    create_folders()
    add_nuget_packages()
    create_templates()
    if ensure_postgres_docker():
        update_appsettings()
        run_ef_migrations()
    print("\n🎉 Done! Your full .NET project is ready!")
    print("  - REST CRUD with DI, Repository/Service pattern")
    print("  - EF Core + PostgreSQL")
    print("  - Dockerfile + docker-compose (optional)")
    print("\nNext steps:")
    print("  1. Configure your PostgreSQL connection in appsettings.json (ConnectionStrings:PostgresDb)")
    print("  2. dotnet build")
    print("  3. dotnet run (inside Api project)")
    print("  4. Visit http://localhost:5xxx/swagger for REST API")

if __name__ == "__main__":
    main()
