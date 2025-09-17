using Microsoft.EntityFrameworkCore;
    using GenericDotNetProject.Core.Entities;

    namespace GenericDotNetProject.Infrastructure.Data
    {
        public class AppDbContext : DbContext
        {
            public AppDbContext(DbContextOptions<AppDbContext> options) : base(options) { }

            public DbSet<SampleEntity> Samples { get; set; }
        }
    }
