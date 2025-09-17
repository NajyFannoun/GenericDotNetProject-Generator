using GenericDotNetProject.Core.Entities;
    using GenericDotNetProject.Core.Interfaces;
    using System.Collections.Generic;
    using System.Threading.Tasks;

    namespace GenericDotNetProject.Core.Services
    {
        public class SampleService : IService<SampleEntity>
        {
            private readonly IRepository<SampleEntity> _repository;
            public SampleService(IRepository<SampleEntity> repository) => _repository = repository;

            public Task<SampleEntity> CreateAsync(SampleEntity entity) => _repository.AddAsync(entity);
            public Task<IEnumerable<SampleEntity>> GetAllAsync() => _repository.GetAllAsync();
            public Task<SampleEntity?> GetAsync(int id) => _repository.GetAsync(id);
        }
    }
