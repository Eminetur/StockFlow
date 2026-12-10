import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useSidebarStore = defineStore('sidebar', () => {
  // State
  const isCollapsed = ref(false)
  const isMobile = ref(false)
  const activeSubmenus = ref(new Set())
  const windowWidth = ref(0)

const menuItems = ref([
  {
    id: 'main',
    type: 'header',
    title: 'STOCKFLOW'
  },
  {
    id: 'dashboard',
    type: 'link',
    title: 'Genel Bakış',
    icon: 'pe-7s-rocket',
    route: '/'
  },
  {
    id: 'product-management',
    type: 'header',
    title: 'ÜRÜN VE DEPO YÖNETİMİ'
  },
  {
    id: 'products',
    type: 'submenu',
    title: 'Ürün Yönetimi',
    icon: 'pe-7s-box2',
    children: [
      {
        id: 'product-list',
        title: 'Ürünler',
        route: '/products'
      },
      {
        id: 'categories',
        title: 'Kategoriler',
        route: '/categories'
      }
    ]
  },
  {
    id: 'warehouse-management',
    type: 'submenu',
    title: 'Depo Yönetimi',
    icon: 'pe-7s-display1',
    children: [
      {
        id: 'warehouses',
        title: 'Depolar',
        route: '/warehouses'
      },
      {
        id: 'stock-movements',
        title: 'Stok Hareketleri',
        route: '/stock-movements'
      }
    ]
  },
  {
    id: 'orders',
    type: 'link',
    title: 'Siparişler',
    icon: 'pe-7s-cart',
    route: '/orders'
  },
  {
    id: 'reports',
    type: 'link',
    title: 'Raporlar',
    icon: 'pe-7s-graph',
    route: '/reports'
  },
  {
    id: 'users',
    type: 'link',
    title: 'Kullanıcılar',
    icon: 'pe-7s-users',
    route: '/users'
  },
  {
    id: 'settings',
    type: 'link',
    title: 'Ayarlar',
    icon: 'pe-7s-config',
    route: '/settings'
  }
])

  // Computed properties
  const mobileBreakpoint = computed(() => 1350)

  const shouldAutoCollapse = computed(() => {
    return windowWidth.value < mobileBreakpoint.value
  })

  // Actions
  const toggleCollapse = () => {
    isCollapsed.value = !isCollapsed.value
    updateBodyClasses()

    // Close all submenus when collapsing
    if (isCollapsed.value) {
      activeSubmenus.value.clear()
    }
  }

  const setCollapsed = collapsed => {
    isCollapsed.value = collapsed
    updateBodyClasses()
  }

  const updateWindowWidth = width => {
    windowWidth.value = width
    isMobile.value = width < mobileBreakpoint.value

    // Auto-collapse on mobile
    if (shouldAutoCollapse.value) {
      setCollapsed(true)
    }
  }

  const toggleSubmenu = submenuId => {
    if (activeSubmenus.value.has(submenuId)) {
      activeSubmenus.value.delete(submenuId)
    } else {
      activeSubmenus.value.add(submenuId)
    }
  }

  const setActiveSubmenu = (submenuId, isActive) => {
    if (isActive) {
      activeSubmenus.value.add(submenuId)
    } else {
      activeSubmenus.value.delete(submenuId)
    }
  }

  const isSubmenuActive = submenuId => {
    return activeSubmenus.value.has(submenuId)
  }

  const updateActiveSubmenuFromRoute = currentRoute => {
    // Clear all active submenus first
    activeSubmenus.value.clear()

    // Find which submenu contains the current route
    const routeMap = {
      '/pages/': 'pages',
      '/elements/': 'elements',
      '/components/': 'components',
      '/forms/': 'forms'
    }

    Object.entries(routeMap).forEach(([pathPrefix, submenuId]) => {
      if (currentRoute.startsWith(pathPrefix)) {
        activeSubmenus.value.add(submenuId)
      }
    })
  }

  const updateBodyClasses = () => {
    const body = document.body
    if (isCollapsed.value) {
      body.classList.add('closed-sidebar')
      if (isMobile.value) {
        body.classList.add('closed-sidebar-md')
      }
    } else {
      body.classList.remove('closed-sidebar', 'closed-sidebar-md', 'closed-sidebar-open')
    }
  }

  const initializeSidebar = currentRoute => {
    // Set initial window width
    updateWindowWidth(window.innerWidth)

    // Set active submenu based on current route
    updateActiveSubmenuFromRoute(currentRoute)

    // Apply initial body classes
    updateBodyClasses()
  }

  // Getters
  const getMenuItems = computed(() => menuItems.value)
  const getIsCollapsed = computed(() => isCollapsed.value)
  const getIsMobile = computed(() => isMobile.value)
  const getActiveSubmenus = computed(() => Array.from(activeSubmenus.value))

  return {
    // State
    isCollapsed,
    isMobile,
    activeSubmenus,
    windowWidth,
    menuItems,

    // Computed
    mobileBreakpoint,
    shouldAutoCollapse,
    getMenuItems,
    getIsCollapsed,
    getIsMobile,
    getActiveSubmenus,

    // Actions
    toggleCollapse,
    setCollapsed,
    updateWindowWidth,
    toggleSubmenu,
    setActiveSubmenu,
    isSubmenuActive,
    updateActiveSubmenuFromRoute,
    updateBodyClasses,
    initializeSidebar
  }
})
