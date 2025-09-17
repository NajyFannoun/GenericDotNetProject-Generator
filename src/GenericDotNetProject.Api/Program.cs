using GenericDotNetProject.Core.Entities;
    using GenericDotNetProject.Core.Interfaces;
    using GenericDotNetProject.Core.Services;
    using GenericDotNetProject.Infrastructure.Data;
    using GenericDotNetProject.Infrastructure.Repositories;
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
