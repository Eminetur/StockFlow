
import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(
    import.meta.env.PROD ? '/architectui-vue-free/' : '/'
  ),

  scrollBehavior() {
    return { top: 0, behavior: 'smooth' }
  },

  routes: [
    {
      path: '/login',
      name: 'login',
      component: () => import('../assets/pages/login.vue'),
      meta: { guestOnly: true }
    },
    {
      path: '/',
      name: 'dashboard',
      component: () => import('../DemoPages/Dashboards/Analytics.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/products',
      name: 'products',
      component: () => import('../views/Products.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/categories',
      name: 'categories',
      component: () => import('../views/Categories.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/warehouses',
      name: 'warehouses',
      component: () => import('../views/Warehouses.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/stock-movements',
      name: 'stock-movements',
      component: () => import('../views/StockMovements.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/orders',
      name: 'orders',
      component: () => import('../views/Orders.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/reports',
      name: 'reports',
      component: () => import('../views/Reports.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/users',
      name: 'users',
      component: () => import('../views/Users.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/settings',
      name: 'settings',
      component: () => import('../views/Settings.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/:pathMatch(.*)*',
      redirect: '/'
    }
  ]
})

// ==========================================
// ROUTE GUARD
// ==========================================

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('stockflow_token')

  if (to.meta.requiresAuth && !token) {
    next('/login')
    return
  }

  if (to.meta.guestOnly && token) {
    next('/')
    return
  }

  next()
})

export default router
