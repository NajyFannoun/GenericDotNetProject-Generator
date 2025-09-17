using System.Collections.Generic;
    using System.Threading.Tasks;

    namespace GenericDotNetProject.Core.Interfaces
    {
        public interface IService<T> where T : class
        {
            Task<IEnumerable<T>> GetAllAsync();
            Task<T?> GetAsync(int id);
            Task<T> CreateAsync(T entity);
        }
    }
