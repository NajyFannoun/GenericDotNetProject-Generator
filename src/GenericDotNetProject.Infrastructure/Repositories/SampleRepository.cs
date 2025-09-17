using GenericDotNetProject.Core.Entities;
    using GenericDotNetProject.Core.Interfaces;
    using GenericDotNetProject.Infrastructure.Data;
    using Microsoft.EntityFrameworkCore;
    using System.Collections.Generic;
    using System.Threading.Tasks;

    namespace GenericDotNetProject.Infrastructure.Repositories
    {
        public class SampleRepository : IRepository<SampleEntity>
        {
            private readonly AppDbContext _context;
            public SampleRepository(AppDbContext context) => _context = context;

            public async Task<SampleEntity> AddAsync(SampleEntity entity)
            {
                _context.Samples.Add(entity);
                await _context.SaveChangesAsync();
                return entity;
            }

            public async Task<SampleEntity?> GetAsync(int id) => await _context.Samples.FindAsync(id);

            public async Task<IEnumerable<SampleEntity>> GetAllAsync() => await _context.Samples.ToListAsync();
        }
    }
