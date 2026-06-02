// script.js
(function() {
  // Левая колонка: категории
  const leftCategories = [
    "Плитка", "Линолеум", "Плитка керамическая", "Сухие смеси",
    "Герметики, клеи, пена", "ГКЛ и профиль", "Теплые полы",
    "Двери и комплектующие", "Инструмент", "Крепеж", "Краска",
    "Напольные покрытия", "Скобяные изделия", "Обои", "Потолочная панель",
    "Панели", "Моющие препараты", "Арматура композитная", "Теплоизоляция",
    "Фанера, OSB, ДВП", "Сантехника", "Строительные материалы"
  ];

  // Список товаров для правой сетки
  const productList = [
    "Керамогранит", "Плитка", "Линолеум",
    "Плитка керамическая", "Сухие смеси", "Герметики, клеи, пена",
    "Гкл и профиль", "Теплые полы"
  ];

  // Генерация сетки: 6 столбцов × 8 строк
  function generateFullProductList() {
    let result = [];
    for (let col = 0; col < 6; col++) {
      for (let row = 0; row < productList.length; row++) {
        result.push(productList[row]);
      }
    }
    return result;
  }

  const fullProductList = generateFullProductList();

  // Рендер левой колонки — КАЖДАЯ КАТЕГОРИЯ ВЕДЁТ НА catalog.html
  function renderCategories() {
    const container = document.getElementById('categoriesList');
    if (!container) return;
    container.innerHTML = '';
    leftCategories.forEach(cat => {
      const li = document.createElement('li');
      li.textContent = cat;
      // ПРИ КЛИКЕ — ПЕРЕХОД НА СТРАНИЦУ КАТАЛОГА
      li.addEventListener('click', () => {
        window.location.href = 'catalog.html';
      });
      container.appendChild(li);
    });
  }

  // Рендер правой сетки — КАЖДЫЙ ТОВАР ВЕДЁТ НА catalog.html
  function renderProductsGrid() {
    const container = document.getElementById('productsGrid');
    if (!container) return;
    container.innerHTML = '';
    
    fullProductList.forEach(productName => {
      const item = document.createElement('div');
      item.className = 'product-grid-item';
      item.innerHTML = `
        <div class="product-grid-item__name">${escapeHtml(productName)}</div>
      `;
      // ПРИ КЛИКЕ — ПЕРЕХОД НА СТРАНИЦУ КАТАЛОГА
      item.addEventListener('click', () => {
        window.location.href = 'catalog.html';
      });
      container.appendChild(item);
    });
  }

  function escapeHtml(str) {
    return str.replace(/[&<>]/g, function(m) {
      if (m === '&') return '&amp;';
      if (m === '<') return '&lt;';
      if (m === '>') return '&gt;';
      return m;
    });
  }

  // Открытие/закрытие каталога
  function initCatalog() {
    const catalogBtn = document.getElementById('catalogBtn');
    const overlay = document.getElementById('catalogOverlay');
    const sidebar = document.getElementById('catalogSidebar');
    const closeBtn = document.getElementById('closeCatalogBtn');

    if (!catalogBtn || !overlay || !sidebar) return;

    function openCatalog() {
      sidebar.classList.add('open');
      overlay.classList.add('active');
      document.body.style.overflow = 'hidden';
    }

    function closeCatalog() {
      sidebar.classList.remove('open');
      overlay.classList.remove('active');
      document.body.style.overflow = '';
    }

    catalogBtn.addEventListener('click', openCatalog);
    closeBtn.addEventListener('click', closeCatalog);
    overlay.addEventListener('click', closeCatalog);

    document.addEventListener('keydown', function(e) {
      if (e.key === 'Escape' && sidebar.classList.contains('open')) {
        closeCatalog();
      }
    });
  }

  renderCategories();
  renderProductsGrid();
  initCatalog();
})();