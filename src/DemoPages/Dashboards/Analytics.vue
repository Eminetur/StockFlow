
<template>
  <div>
    <page-title
      :heading="heading"
      :subheading="subheading"
      :icon="icon"
    />

    <!-- KPI KARTLARI -->
    <div class="row">
      <div
        v-for="stat in statistics"
        :key="stat.title"
        class="col-md-6 col-xl-4 col-xxl-2"
      >
        <div class="card mb-3 widget-chart widget-chart2 text-start">
          <div class="widget-chat-wrapper-outer">
            <div class="widget-chart-content pt-3 ps-3 pb-3">
              <div class="widget-chart-flex align-items-center justify-content-center">
                <div class="dashboard-icon" :class="stat.iconBg">
                  <i :class="stat.icon"></i>
                </div>

                <div class="widget-numbers mx-auto text-center">
  {{ stat.value }}
</div>
              </div>

              <h6 class="widget-subheading mb-1 mt-3">
                {{ stat.title }}
              </h6>

              <div class="dashboard-change" :class="stat.changeColor">
                <i :class="stat.changeIcon"></i>
                {{ stat.change }}
                <span class="text-muted ms-1">{{ stat.description }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- GRAFİKLER -->
    <div class="row">
      <div class="col-lg-8">
        <div class="mb-3 card">
          <div class="card-header-tab card-header">
            <div class="card-header-title font-size-lg fw-normal">
              <i class="header-icon lnr-chart-bars icon-gradient bg-happy-green"></i>
              Stok Hareketleri
            </div>

            <div class="btn-actions-pane-right">
              <select
                v-model="movementPeriod"
                class="form-select form-select-sm"
              >
                <option value="6">Son 6 Ay</option>
                <option value="12">Son 12 Ay</option>
              </select>
            </div>
          </div>

          <div class="card-body">
            <div class="dashboard-chart">
              <canvas ref="movementCanvas"></canvas>
            </div>
          </div>
        </div>
      </div>

      <div class="col-lg-4">
        <div class="mb-3 card">
          <div class="card-header-tab card-header">
            <div class="card-header-title font-size-lg fw-normal">
              <i class="header-icon lnr-pie-chart icon-gradient bg-happy-itmeo"></i>
              Ürün Kategorileri
            </div>
          </div>

          <div class="card-body">
            <div class="dashboard-doughnut">
              <canvas ref="categoryCanvas"></canvas>
            </div>

            <div class="category-legend mt-3">
              <div
                v-for="category in categories"
                :key="category.name"
                class="category-legend-item"
              >
                <span
                  class="category-dot"
                  :style="{ background: category.color }"
                ></span>

                <span>{{ category.name }}</span>
                <strong class="ms-auto">
                  {{ category.count }}
                </strong>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- SİPARİŞ VE DEPO -->
    <div class="row">
      <div class="col-lg-5">
        <div class="mb-3 card">
          <div class="card-header-tab card-header">
            <div class="card-header-title font-size-lg fw-normal">
              <i class="header-icon lnr-cart icon-gradient bg-amy-crisp"></i>
              Sipariş Durumu
            </div>
          </div>

          <div class="card-body">
            <div class="order-total">
              <div>
                <div class="text-muted text-uppercase small">
                  Toplam Sipariş
                </div>
                <div class="order-total-number">
                  {{ orderSummary.total }}
                </div>
              </div>

              <div class="order-total-icon">
                <i class="pe-7s-cart"></i>
              </div>
            </div>

            <div
              v-for="status in orderSummary.statuses"
              :key="status.name"
              class="order-status-row"
            >
              <div class="d-flex justify-content-between mb-2">
                <span>{{ status.name }}</span>
                <strong>{{ status.count }}</strong>
              </div>

              <div class="progress">
                <div
                  class="progress-bar"
                  :class="status.color"
                  :style="{ width: status.percentage + '%' }"
                ></div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-lg-7">
        <div class="mb-3 card">
          <div class="card-header-tab card-header">
            <div class="card-header-title font-size-lg fw-normal">
              <i class="header-icon lnr-apartment icon-gradient bg-malibu-beach"></i>
              Depo Doluluk Durumu
            </div>
          </div>

          <div class="card-body">
            <div
              v-for="warehouse in warehousesWithPercentage"
              :key="warehouse.name"
              class="warehouse-row"
            >
              <div class="d-flex justify-content-between align-items-center mb-2">
                <div>
                  <strong>{{ warehouse.name }}</strong>
                  <div class="text-muted small">
                    {{ warehouse.location }}
                  </div>
                </div>

                <strong>{{ warehouse.stock.toLocaleString('tr-TR') }} adet</strong>
<div class="text-muted small">
  {{ warehouse.productCount || 0 }} farklı ürün
</div>
              </div>

              <div class="progress warehouse-progress">
                <div
                  class="progress-bar"
                  :class="warehouse.color"
                  :style="{ width: warehouse.percentage + '%' }"
                ></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- SON HAREKETLER VE KRİTİK STOK -->
    <div class="row">
      <div class="col-lg-8">
        <div class="card-hover-shadow-2x mb-3 card">
          <div class="card-header-tab card-header">
            <div class="card-header-title font-size-lg fw-normal">
              <i class="header-icon lnr-history icon-gradient bg-plum-plate"></i>
              Son Stok Hareketleri
            </div>

            <div class="btn-actions-pane-right">
              <router-link
                to="/stock-movements"
                class="btn btn-sm btn-outline-primary"
              >
                Tümünü Gör
              </router-link>
            </div>
          </div>

          <div class="table-responsive">
            <table class="align-middle mb-0 table table-borderless table-hover">
              <thead>
                <tr>
                  <th>Referans</th>
                  <th>Ürün</th>
                  <th>Depo</th>
                  <th>İşlem</th>
                  <th class="text-end">Miktar</th>
                </tr>
              </thead>

              <tbody>
                <tr
                  v-for="movement in recentMovements"
                  :key="movement.reference"
                >
                  <td>
                    <strong>{{ movement.reference }}</strong>
                    <div class="text-muted small">
                      {{ movement.date }}
                    </div>
                  </td>

                  <td>{{ movement.product }}</td>
                  <td>{{ movement.warehouse }}</td>

                  <td>
                   <span class="badge bg-light text-dark">
  {{ movement.type }}
</span>
                  </td>

                  <td
                    class="text-end fw-bold"
                    :class="movement.textColor"
                  >
                    {{ movement.quantity }}
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <!-- KRİTİK STOK -->
      <div class="col-lg-4">
        <div class="card-hover-shadow-2x mb-3 card">
          <div class="card-header-tab card-header">
            <div class="card-header-title font-size-lg fw-normal">
              <i class="header-icon lnr-warning icon-gradient bg-love-kiss"></i>
              Kritik Stok Uyarıları
            </div>

            <div class="btn-actions-pane-right">
              <span class="badge bg-danger">
                {{ lowStockProducts.length }} Ürün
              </span>
            </div>
          </div>

          <div class="card-body p-0">
            <router-link
              v-for="product in lowStockProducts"
              :key="product.name"
              to="/products"
              class="low-stock-item"
            >
              <div class="low-stock-icon">
                <i class="pe-7s-box2"></i>
              </div>

              <div class="flex-grow-1">
                <strong>{{ product.name }}</strong>

                <div class="text-muted small">
                  SKU: {{ product.sku }}
                </div>

                <div class="progress mt-2">
                  <div
                    class="progress-bar bg-danger"
                    :style="{ width: product.percentage + '%' }"
                  ></div>
                </div>
              </div>

              <div class="text-end">
                <strong class="text-danger">
                  {{ product.stock }}
                </strong>
                <div class="text-muted small">Stok</div>
              </div>
            </router-link>
          </div>

          <div class="card-footer text-center">
            <router-link to="/products" class="btn btn-link btn-sm">
              Ürünleri Görüntüle
            </router-link>
          </div>
        </div>
      </div>
    </div>

    <!-- SON SİPARİŞLER -->
    <div class="card-hover-shadow-2x mb-3 card">
      <div class="card-header-tab card-header">
        <div class="card-header-title font-size-lg fw-normal">
          <i class="header-icon lnr-cart icon-gradient bg-happy-green"></i>
          Son Siparişler
        </div>

        <div class="btn-actions-pane-right">
          <router-link
            to="/orders"
            class="btn btn-sm btn-outline-primary"
          >
            Tüm Siparişler
          </router-link>
        </div>
      </div>

      <div class="table-responsive">
        <table class="align-middle mb-0 table table-borderless table-hover">
          <thead>
            <tr>
              <th>Sipariş No</th>
              <th>Müşteri</th>
              <th>Tarih</th>
              <th>Ödeme</th>
              <th>Durum</th>
              <th class="text-end">Tutar</th>
            </tr>
          </thead>

         <tbody>
  <tr
    v-for="order in recentOrders"
    :key="order.number"
  >
    <td>
      <strong class="text-dark">{{ order.number }}</strong>
    </td>

    <td class="text-dark">{{ order.customer }}</td>
    <td class="text-dark">{{ order.date }}</td>

    <td>
      <span class="badge" :class="order.paymentBadge">
        {{ order.payment }}
      </span>
    </td>

    <td>
      <span class="badge" :class="order.statusBadge">
        {{ order.status }}
      </span>
    </td>

    <td class="text-end fw-bold text-dark">
      {{ formatCurrency(order.total) }}
    </td>
  </tr>
</tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, watch, nextTick } from 'vue'
import Chart from 'chart.js/auto'
import PageTitle from '../../Layout/Components/PageTitle.vue'
import api from '../../services/api'
import { useUsersStore } from '../../stores/users'
// GERÇEK API VERİLERİ
// GERÇEK API VERİLERİ
const products = ref([])
const usersStore = useUsersStore()
const apiCategories = ref([])
const apiWarehouses = ref([])
const movements = ref([])
const orders = ref([])
const dashboardLoading = ref(false)

// KPI KARTLARI
const statistics = computed(() => [
  {
    title: 'Toplam Ürün',
    value: products.value.length.toLocaleString('tr-TR'),
    icon: 'pe-7s-box2',
    iconBg: 'bg-primary',
    change: 'Kayıtlı ürün',
    description: 'toplam ürün',
    changeColor: 'text-success',
    changeIcon: 'pe-7s-graph1'
  },
  {
    title: 'Toplam Depo',
    value: apiWarehouses.value.length.toString(),
    icon: 'pe-7s-home',
    iconBg: 'bg-info',
    change: 'Aktif depo',
    description: 'depo sayısı',
    changeColor: 'text-success',
    changeIcon: 'pe-7s-angle-up'
  },
  {
    title: 'Toplam Stok Değeri',
    value: formatCurrency(
      products.value.reduce(
        (total, p) => total + Number(p.price || 0) * Number(p.stock || 0),
        0
      )
    ),
    icon: 'pe-7s-cash',
    iconBg: 'bg-success',
    change: 'Güncel değer',
    description: 'stokların toplam değeri',
    changeColor: 'text-success',
    changeIcon: 'pe-7s-graph1'
  },
  {
    title: 'Bekleyen Sipariş',
    value: orders.value.filter(o =>
      ['pending', 'processing', 'preparing'].includes(
        String(o.status).toLowerCase()
      )
    ).length.toString(),
    icon: 'pe-7s-cart',
    iconBg: 'bg-warning',
    change: 'Bekleyen',
    description: 'işlem bekliyor',
    changeColor: 'text-warning',
    changeIcon: 'pe-7s-attention'
  },
  {
    title: 'Kritik Stok',
    value: products.value.filter(
      p => Number(p.stock) <= Number(p.min_stock)
    ).length.toString(),
    icon: 'pe-7s-attention',
    iconBg: 'bg-danger',
    change: 'Kontrol edilmeli',
    description: 'kritik stoktaki ürünler',
    changeColor: 'text-danger',
    changeIcon: 'pe-7s-angle-up'
  },
{
  title: 'Aktif Kullanıcı',
  value: usersStore.users.filter(user => user.status === 'active').length.toString(),
  icon: 'pe-7s-users',
  iconBg: 'bg-focus',
  change: 'Aktif hesap',
  description: 'kayıtlı kullanıcı',
  changeColor: 'text-success',
  changeIcon: 'pe-7s-user'
}
])

function formatCurrency(value) {
  return new Intl.NumberFormat('tr-TR', {
    style: 'currency',
    currency: 'TRY',
    maximumFractionDigits: 0
  }).format(value)
}

const categoryColors = ['#3f6ad8', '#16aaff', '#f7b924', '#3ac47d', '#d92550']

const categories = computed(() =>
  apiCategories.value.map((category, index) => ({
    name: category.name,
    count: products.value.filter(
      p => Number(p.category_id) === Number(category.id)
    ).length,
    color: categoryColors[index % categoryColors.length]
  }))
)


const movementData = computed(() => {
  const count = Number(movementPeriod.value)
  const now = new Date()
  const months = []

  for (let i = count - 1; i >= 0; i--) {
    const date = new Date(
      now.getFullYear(),
      now.getMonth() - i,
      1
    )

    months.push({
      year: date.getFullYear(),
      month: date.getMonth(),
      label: date.toLocaleDateString('tr-TR', {
        month: 'long'
      }),
      incoming: 0,
      outgoing: 0
    })
  }

  movements.value.forEach(movement => {
    if (!movement.created_at) return

    const date = new Date(movement.created_at)
    const month = months.find(item =>
      item.year === date.getFullYear() &&
      item.month === date.getMonth()
    )

    if (!month) return

    const type = String(movement.movement_type).toLowerCase()

    if (['in', 'entry', 'stock_in'].includes(type)) {
      month.incoming += Number(movement.quantity || 0)
    } else if (['out', 'exit', 'stock_out'].includes(type)) {
      month.outgoing += Number(movement.quantity || 0)
    }
  })

  return {
    labels: months.map(item =>
      item.label.charAt(0).toLocaleUpperCase('tr-TR') +
      item.label.slice(1)
    ),
    incoming: months.map(item => item.incoming),
    outgoing: months.map(item => item.outgoing)
  }
})


const orderSummary = computed(() => {
  const total = orders.value.length

  const groups = [
    { name: 'Teslim Edildi', keys: ['delivered', 'completed'], color: 'bg-success' },
    { name: 'Hazırlanıyor', keys: ['processing', 'preparing'], color: 'bg-info' },
    { name: 'Beklemede', keys: ['pending'], color: 'bg-warning' },
    { name: 'İptal Edildi', keys: ['cancelled', 'canceled'], color: 'bg-danger' }
  ]

  return {
    total,
    statuses: groups.map(group => {
      const count = orders.value.filter(order =>
        group.keys.includes(String(order.status).toLowerCase())
      ).length

      return {
        name: group.name,
        count,
        percentage: total ? Math.round(count / total * 100) : 0,
        color: group.color
      }
    })
  }
})

const warehousesWithPercentage = computed(() => {
  const totalStock = apiWarehouses.value.reduce(
    (total, warehouse) => total + Number(warehouse.stock || 0),
    0
  )

  return apiWarehouses.value.map(warehouse => {
    const percentage = totalStock > 0
      ? Math.round(Number(warehouse.stock || 0) / totalStock * 100)
      : 0

    return {
      ...warehouse,
      percentage,
      productCount: 0,
      color: 'bg-info'
    }
  })
})

const recentMovements = computed(() =>
  [...movements.value].reverse().slice(0, 5).map(movement => {
    const product = products.value.find(p => p.id === movement.product_id)
    const warehouse = apiWarehouses.value.find(
      w => w.id === movement.warehouse_id
    )
    const incoming = ['in', 'entry', 'stock_in'].includes(
      String(movement.movement_type).toLowerCase()
    )

    return {
      reference: movement.request_id || `MOV-${movement.id}`,
      product: product?.name || `Ürün #${movement.product_id}`,
      warehouse: warehouse?.name || `Depo #${movement.warehouse_id}`,
      type: incoming ? 'Stok Girişi' : 'Stok Çıkışı',
      badge: incoming ? 'bg-success' : 'bg-danger',
      quantity: `${incoming ? '+' : '-'}${movement.quantity}`,
      textColor: 'text-dark',
      date: movement.created_at
  ? new Date(movement.created_at).toLocaleString('tr-TR')
  : '-'

    }
  })
)

const lowStockProducts = computed(() =>
  products.value
    .filter(p => Number(p.stock) <= Number(p.min_stock))
    .map(p => ({
      name: p.name,
      sku: p.sku,
      stock: p.stock,
      percentage: Number(p.min_stock) > 0
        ? Math.min(100, Math.round(Number(p.stock) / Number(p.min_stock) * 100))
        : 0
    }))
)

const recentOrders = computed(() =>
  [...orders.value].reverse().slice(0, 4).map(order => ({
    number: order.order_no,
    customer: order.customer_name,
    date: '-',
    payment: order.payment_status,
    paymentBadge: ['paid', 'completed'].includes(
      String(order.payment_status).toLowerCase()
    ) ? 'bg-success' : 'bg-warning',
    status: order.status,
    statusBadge: ['delivered', 'completed'].includes(
      String(order.status).toLowerCase()
    ) ? 'bg-success' : 'bg-info',
    total: order.total_amount
  }))
)



const fetchDashboardData = async () => {
  dashboardLoading.value = true

  try {
    const [
      productsResponse,
      categoriesResponse,
      warehousesResponse,
      movementsResponse,
      ordersResponse
    ] = await Promise.all([
      api.get('/products/'),
      api.get('/categories/'),
      api.get('/warehouses/'),
      api.get('/stock-movements/'),
      api.get('/orders/')
    ])

    products.value = productsResponse.data
    apiCategories.value = categoriesResponse.data
    movements.value = movementsResponse.data
    orders.value = ordersResponse.data

    apiWarehouses.value = await Promise.all(
      warehousesResponse.data.map(async warehouse => {
        const response = await api.get(
          `/warehouses/${warehouse.id}/stocks`
        )

        return {
          ...warehouse,
          stock: response.data.reduce(
  (total, item) => total + Number(item.quantity || 0),
  0
),
productCount: response.data.filter(
  item => Number(item.quantity) > 0
).length,
location: warehouse.address || '-'
        }
      })
    )

  } catch (error) {
    console.error('Dashboard verileri yüklenemedi:', error)
  } finally {
    dashboardLoading.value = false
  }
}


const heading = 'Genel Bakış'
const subheading = 'StockFlow envanter ve operasyon yönetim paneli'
const icon = 'pe-7s-graph icon-gradient bg-tempting-azure'

const movementCanvas = ref(null)
const categoryCanvas = ref(null)
const movementPeriod = ref('6')

let movementChart = null
let categoryChart = null




function createMovementChart() {
  if (!movementCanvas.value) return

  movementChart?.destroy()

  const data = movementData.value

  movementChart = new Chart(movementCanvas.value, {
    type: 'bar',

    data: {
      labels: data.labels,

      datasets: [
        {
          label: 'Stok Girişi',
          data: data.incoming,
          backgroundColor: '#3ac47d',
          borderRadius: 6,
          borderSkipped: false,
          barPercentage: 0.55,
          categoryPercentage: 0.7
        },
        {
          label: 'Stok Çıkışı',
          data: data.outgoing,
          backgroundColor: '#d92550',
          borderRadius: 6,
          borderSkipped: false,
          barPercentage: 0.55,
          categoryPercentage: 0.7
        }
      ]
    },

    options: {
      responsive: true,
      maintainAspectRatio: false,

      interaction: {
        mode: 'index',
        intersect: false
      },

      animation: {
        duration: 700
      },

      plugins: {
        legend: {
          position: 'bottom',
          labels: {
            usePointStyle: true,
            padding: 20,
            boxWidth: 8
          }
        },

        tooltip: {
          backgroundColor: '#252b36',
          padding: 12,
          cornerRadius: 8,

          callbacks: {
            label(context) {
              return `${context.dataset.label}: ${context.parsed.y.toLocaleString('tr-TR')} adet`
            }
          }
        }
      },

      scales: {
        x: {
          grid: {
            display: false
          },
          ticks: {
            color: '#888'
          }
        },

        y: {
          beginAtZero: true,
          grid: {
            color: '#f0f1f4'
          },
          ticks: {
            precision: 0,
            color: '#888'
          }
        }
      }
    }
  })
}



 // KATEGORİ GRAFİĞİ
function createCategoryChart() {
  if (!categoryCanvas.value) return

  categoryChart?.destroy()

  categoryChart = new Chart(categoryCanvas.value, {
    type: 'doughnut',

    data: {
      labels: categories.value.map(item => item.name),

      datasets: [
        {
          data: categories.value.map(item => item.count),
          backgroundColor: categories.value.map(item => item.color),
          borderWidth: 0,
          hoverOffset: 8,
          spacing: 3
        }
      ]
    },

    options: {
      responsive: true,
      maintainAspectRatio: false,
      cutout: '68%',

      animation: {
        animateRotate: true,
        duration: 800
      },

      plugins: {
        legend: {
          display: false
        },

        tooltip: {
          backgroundColor: '#252b36',
          padding: 12,
          cornerRadius: 8,

          callbacks: {
            label(context) {
              return `${context.label}: ${context.parsed} ürün`
            }
          }
        }
      }
    }
  })

}

// GRAFİK DÖNEMİ DEĞİŞTİĞİNDE YENİLE
watch(movementPeriod, () => {
  createMovementChart()
})

// SAYFA AÇILDIĞINDA
onMounted(async () => {
  await fetchDashboardData()
  await nextTick()

  createMovementChart()
  createCategoryChart()
})

// SAYFADAN AYRILIRKEN GRAFİKLERİ TEMİZLE
onBeforeUnmount(() => {
  movementChart?.destroy()
  categoryChart?.destroy()
})
</script>

<style scoped>
.dashboard-icon {
  width: 42px;
  height: 42px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  font-size: 23px;
  flex-shrink: 0;
}

.dashboard-change {
  font-size: 11px;
  margin-top: 5px;
}

.dashboard-chart {
  position: relative;
  height: 310px;
}

.dashboard-doughnut {
  position: relative;
  height: 210px;
}

.category-legend-item {
  display: flex;
  align-items: center;
  gap: 9px;
  padding: 8px 0;
  font-size: 12px;
  border-bottom: 1px solid #f2f3f5;
}

.category-legend-item:last-child {
  border-bottom: 0;
}

.category-dot {
  width: 9px;
  height: 9px;
  border-radius: 50%;
  flex-shrink: 0;
}

.order-total {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 0 20px;
  border-bottom: 1px solid #eee;
  margin-bottom: 15px;
}

.order-total-number {
  font-size: 32px;
  font-weight: 700;
  color: #3f6ad8;
}

.order-total-icon {
  width: 55px;
  height: 55px;
  border-radius: 12px;
  background: #e8efff;
  color: #3f6ad8;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 27px;
}

.order-status-row {
  margin-bottom: 19px;
  font-size: 12px;
}

.order-status-row:last-child {
  margin-bottom: 0;
}

.warehouse-row {
  margin-bottom: 22px;
}

.warehouse-row:last-child {
  margin-bottom: 0;
}

.warehouse-row strong {
  font-size: 13px;
}

.warehouse-progress {
  height: 8px;
  border-radius: 10px;
  overflow: hidden;
}

.warehouse-progress .progress-bar {
  border-radius: 10px;
  transition: width 0.6s ease;
}

.low-stock-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px;
  border-bottom: 1px solid #f0f1f4;
  text-decoration: none;
  color: inherit;
  transition: background 0.2s ease;
}

.low-stock-item:hover {
  background: #f8f9fc;
  color: inherit;
}

.low-stock-item:last-child {
  border-bottom: 0;
}

.low-stock-item strong {
  font-size: 12px;
}

.low-stock-icon {
  width: 38px;
  height: 38px;
  border-radius: 8px;
  background: #fff0f1;
  color: #d92550;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 21px;
  flex-shrink: 0;
}

.low-stock-item .progress {
  height: 5px;
  border-radius: 10px;
  overflow: hidden;
}

.low-stock-item .progress-bar {
  border-radius: 10px;
}

@media (max-width: 991px) {
  .dashboard-chart {
    height: 280px;
  }
}

@media (max-width: 768px) {
  .dashboard-chart {
    height: 240px;
  }

  .dashboard-doughnut {
    height: 190px;
  }

  .low-stock-item {
    padding: 13px;
    gap: 9px;
  }

  .order-total-number {
    font-size: 27px;
  }
}
/* KPI SAYILARINI ORTALA */
.widget-chart-flex {
  display: flex;
  align-items: center;
  justify-content: center;
}

.widget-chart-flex .widget-numbers {
  margin-left: 0 !important;
  text-align: center;
  flex: 1;
  font-size: 32px;
  transform: translateX(-25px);
}
</style>
