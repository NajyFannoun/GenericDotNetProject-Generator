using GenericDotNetProject.Core.Entities;
    using GenericDotNetProject.Core.Interfaces;
    using Microsoft.AspNetCore.Mvc;
    using System.Threading.Tasks;

    namespace GenericDotNetProject.Api.Controllers
    {
        [ApiController]
        [Route("api/[controller]")]
        public class SampleController : ControllerBase
        {
            private readonly IService<SampleEntity> _service;
            public SampleController(IService<SampleEntity> service) => _service = service;

            [HttpGet]
            public async Task<IActionResult> GetAll() => Ok(await _service.GetAllAsync());

            [HttpGet("{id}")]
            public async Task<IActionResult> Get(int id)
            {
                var entity = await _service.GetAsync(id);
                return entity == null ? NotFound() : Ok(entity);
            }

            [HttpPost]
            public async Task<IActionResult> Create([FromBody] SampleEntity entity)
            {
                var created = await _service.CreateAsync(entity);
                return CreatedAtAction(nameof(Get), new { id = created.Id }, created);
            }
        }
    }
