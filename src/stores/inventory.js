
import { defineStore } from 'pinia'
import { ref, watch, computed } from 'vue'
import api from '@/services/api'

// localStorage verilerini güvenli şekilde yükle
function loadData(key, fallback) {
  try {
    const saved = localStorage.getItem(key)

    if (saved) {
      const parsed = JSON.parse(saved)

      if (Array.isArray(parsed)) {
        return parsed
      }
    }
  } catch (error) {
    console.error(`${key} yüklenemedi:`, error)
  }

  return fallback
}

export const useInventoryStore = defineStore('inventory', () => {
  // =====================================
  // DEFAULT DATA
  // =====================================

  const defaultProducts = [
    { id: 1, name: 'MacBook Pro 14', sku: 'ELC-001', category: 'Elektronik', description: 'Apple MacBook Pro 14 inç', price: 74999, stock: 18, minStock: 5, unit: 'Adet' },
    { id: 2, name: 'Kablosuz Mouse', sku: 'ELC-002', category: 'Elektronik', description: 'Bluetooth kablosuz mouse', price: 850, stock: 3, minStock: 10, unit: 'Adet' },
    { id: 3, name: 'Mekanik Klavye', sku: 'ELC-003', category: 'Elektronik', description: 'RGB mekanik oyuncu klavyesi', price: 2450, stock: 25, minStock: 8, unit: 'Adet' },
    { id: 4, name: 'Ofis Sandalyesi', sku: 'FUR-001', category: 'Mobilya', description: 'Ergonomik ofis sandalyesi', price: 5200, stock: 12, minStock: 5, unit: 'Adet' },
    { id: 5, name: 'A4 Fotokopi Kağıdı', sku: 'OFF-001', category: 'Ofis Malzemeleri', description: '80 gr A4 fotokopi kağıdı', price: 180, stock: 0, minStock: 15, unit: 'Paket' },
    { id: 6, name: 'HDMI Kablo', sku: 'ELC-004', category: 'Elektronik', description: '2 metre HDMI kablo', price: 220, stock: 2, minStock: 10, unit: 'Adet' }
  ]

  const defaultCategories = [
    { id: 1, name: 'Elektronik', description: 'Elektronik cihazlar ve aksesuarlar' },
    { id: 2, name: 'Mobilya', description: 'Ofis ve ev mobilyaları' },
    { id: 3, name: 'Ofis Malzemeleri', description: 'Ofis ve kırtasiye ürünleri' },
    { id: 4, name: 'Aksesuar', description: 'Çeşitli aksesuar ürünleri' }
  ]

  const defaultWarehouses = [
    { id: 1, name: 'İstanbul Merkez Depo', code: 'WH-001', location: 'İstanbul', manager: 'Ahmet Yılmaz', stock: 450, capacity: 1000, status: 'active' },
    { id: 2, name: 'Ankara Bölge Deposu', code: 'WH-002', location: 'Ankara', manager: 'Mehmet Demir', stock: 720, capacity: 1000, status: 'active' },
    { id: 3, name: 'İzmir Dağıtım Deposu', code: 'WH-003', location: 'İzmir', manager: 'Ayşe Kaya', stock: 180, capacity: 600, status: 'active' },
    { id: 4, name: 'Bursa Deposu', code: 'WH-004', location: 'Bursa', manager: 'Can Yıldız', stock: 0, capacity: 500, status: 'inactive' }
  ]

  // =====================================
  // SHARED STATE
  // =====================================

  const products = ref(loadData('stockflow_products', defaultProducts))
  const categories = ref(loadData('stockflow_categories', defaultCategories))
  const warehouses = ref([])
  const movements = ref([])
  const orders = ref([])
const fetchOrders = async () => {
  try {
    const response = await api.get('/orders/')

    orders.value = response.data

    console.log('Siparişler PostgreSQL üzerinden yüklendi:', orders.value)
  } catch (error) {
    console.error('Siparişler yüklenemedi:', error)
  }
}
  // =====================================
  // API FUNCTIONS
  // =====================================

  const fetchProducts = async () => {
    try {
      const response = await api.get('/products/')
      products.value = response.data
    } catch (error) {
      console.error('Ürünler yüklenemedi:', error)
    }
  }

  const fetchCategories = async () => {
    try {
      const response = await api.get('/categories/')
      categories.value = response.data
    } catch (error) {
      console.error('Kategoriler yüklenemedi:', error)
    }
  }

  const fetchWarehouses = async () => {
    try {
      const response = await api.get('/warehouses/')

      warehouses.value = await Promise.all(
        response.data.map(async warehouse => {
          const stockResponse = await api.get(
            `/warehouses/${warehouse.id}/stocks`
          )

          const stocks = stockResponse.data

          return {
            ...warehouse,
            stock: stocks.reduce(
              (total, item) => total + Number(item.quantity || 0),
              0
            ),
            productCount: stocks.length,
            location: warehouse.address || '-',
            status: warehouse.is_active ? 'active' : 'inactive'
          }
        })
      )
    } catch (error) {
      console.error('Depolar yüklenemedi:', error)
    }
  }

  const fetchMovements = async () => {
  try {
    const response = await api.get('/stock-movements/')

    movements.value = response.data.map(item => {
      const product = products.value.find(
        p => Number(p.id) === Number(item.product_id)
      )

      const warehouse = warehouses.value.find(
        w => Number(w.id) === Number(item.warehouse_id)
      )

      return {
        id: item.id,
        reference: item.request_id || `MOV-${item.id}`,
        product: product?.name || `Ürün #${item.product_id}`,
        productId: item.product_id,
        type: item.movement_type,
        warehouse: warehouse?.name || `Depo #${item.warehouse_id}`,
        warehouseId: item.warehouse_id,
        destination: '',
        destinationId: null,
        quantity: Number(item.quantity),
        date: item.created_at,
        user: 'Admin',
        note: item.description || ''
      }
    })
  } catch (error) {
    console.error('Stok hareketleri yüklenemedi:', error)
  }
}
  // =====================================
  // AUTOMATIC SAVE
  // =====================================

  watch(products, value => {
    localStorage.setItem('stockflow_products', JSON.stringify(value))
  }, { deep: true })

  watch(categories, value => {
    localStorage.setItem('stockflow_categories', JSON.stringify(value))
  }, { deep: true })

  watch(warehouses, value => {
    localStorage.setItem('stockflow_warehouses', JSON.stringify(value))
  }, { deep: true })

  watch(movements, value => {
    localStorage.setItem('stockflow_movements', JSON.stringify(value))
  }, { deep: true })

  watch(orders, value => {
    localStorage.setItem('stockflow_orders', JSON.stringify(value))
  }, { deep: true })

  // =====================================
  // COMPUTED
  // =====================================

  const totalProducts = computed(() => products.value.length)

  const totalStock = computed(() =>
    products.value.reduce(
      (total, product) => total + Number(product.stock || 0),
      0
    )
  )

  const lowStockProducts = computed(() =>
    products.value.filter(
      product => product.stock <= product.minStock
    )
  )

  const activeWarehouses = computed(() =>
    warehouses.value.filter(
      warehouse => warehouse.status === 'active'
    )
  )

  // =====================================
  // PRODUCT ACTIONS
  // =====================================

  function addProduct(product) {
    products.value.unshift({
      ...product,
      id: Date.now()
    })
  }

  function updateProduct(id, updatedProduct) {
    const index = products.value.findIndex(
      product => product.id === id
    )

    if (index !== -1) {
      products.value[index] = { ...updatedProduct, id }
    }
  }

  function deleteProduct(id) {
    products.value = products.value.filter(
      product => product.id !== id
    )
  }

  // =====================================
  // RETURN
  // =====================================

  return {
    products,
    categories,
    warehouses,
    movements,
    orders,

    totalProducts,
    totalStock,
    lowStockProducts,
    activeWarehouses,

    fetchProducts,
    fetchCategories,
    fetchWarehouses,
    fetchMovements,
    fetchOrders,
      

    addProduct,
    updateProduct,
    deleteProduct
  }
})
