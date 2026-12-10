
<template>
  <div class="reports-page">
    <!-- HEADER -->
    <div class="app-page-title">
      <div class="page-title-wrapper">
        <div class="page-title-heading">
          <div>
            Raporlar ve Analizler
            <div class="page-title-subheading">
              İşletmenin performansını analiz et ve raporlarını incele
            </div>
          </div>
        </div>

        <div class="page-title-actions">
          <button class="btn btn-outline-primary me-2" @click="exportCSV">
            <i class="pe-7s-download me-1"></i> CSV İndir
          </button>
          <button class="btn btn-primary" @click="printReport">
            <i class="pe-7s-print me-1"></i> Raporu Yazdır
          </button>
        </div>
      </div>
    </div>

    <!-- DATE FILTERS -->
    <div class="card mb-4 filter-card">
      <div class="card-body">
        <div class="row align-items-end g-3">
          <div class="col-md-4">
            <label class="form-label">Başlangıç Tarihi</label>
            <input v-model="startDate" type="date" class="form-control"
              :max="endDate || undefined" />
          </div>

          <div class="col-md-4">
            <label class="form-label">Bitiş Tarihi</label>
            <input v-model="endDate" type="date" class="form-control"
              :min="startDate || undefined" />
          </div>

          <div class="col-md-4 d-flex gap-2">
            <button class="btn btn-primary flex-grow-1" @click="applyFilter">
              <i class="pe-7s-filter me-1"></i> Uygula
            </button>
            <button class="btn btn-light border" @click="resetFilter">
              <i class="pe-7s-refresh"></i>
            </button>
          </div>
        </div>

        <div v-if="appliedStart || appliedEnd" class="filter-info mt-3">
          <i class="pe-7s-info me-1"></i>
          Rapor dönemi:
          <strong>{{ appliedStart || 'Başlangıç yok' }}</strong>
          -
          <strong>{{ appliedEnd || 'Bitiş yok' }}</strong>
        </div>
      </div>
    </div>

    <!-- STATISTICS -->
    <div class="row g-3 mb-4">
      <div class="col-md-6 col-xl-3" v-for="stat in [
        { label: 'Toplam Satış', value: currency(totalSales), description: 'İptal edilmeyen siparişler', icon: 'pe-7s-cash', color: 'primary' },
        { label: 'Toplam Sipariş', value: totalOrders, description: 'Seçili tarih aralığında', icon: 'pe-7s-cart', color: 'info' },
        { label: 'Toplam Ürün Satışı', value: totalItemsSold, description: 'Satılan ürün adedi', icon: 'pe-7s-box2', color: 'success' },
        { label: 'Ortalama Sipariş', value: currency(averageOrder), description: 'Sipariş başına ortalama tutar', icon: 'pe-7s-graph', color: 'warning' }
      ]" :key="stat.label">
        <div class="card report-stat-card h-100">
          <div class="card-body">
            <div class="d-flex justify-content-between">
              <div>
                <div class="stat-label">{{ stat.label }}</div>
                <div class="stat-value">{{ stat.value }}</div>
                <div class="stat-description">{{ stat.description }}</div>
              </div>
              <div class="stat-icon" :class="`bg-${stat.color}-subtle text-${stat.color}`">
                <i :class="stat.icon"></i>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- CHARTS -->
    <div class="row g-3 mb-4">
      <div class="col-lg-8">
        <div class="card h-100">
          <div class="card-header">
            <div>
              <h5 class="card-title mb-0">Satış Performansı</h5>
              <small class="text-muted">Aylık satış tutarı ve sipariş sayısı</small>
            </div>
            <span class="badge bg-primary-subtle text-primary">Analiz</span>
          </div>
          <div class="card-body chart-container">
            <canvas ref="salesChartCanvas"></canvas>
          </div>
        </div>
      </div>

      <div class="col-lg-4">
        <div class="card h-100">
          <div class="card-header">
            <div>
              <h5 class="card-title mb-0">Kategori Dağılımı</h5>
              <small class="text-muted">Ürün satış adetleri</small>
            </div>
          </div>
          <div class="card-body chart-container">
            <canvas ref="categoryChartCanvas"></canvas>
          </div>
        </div>
      </div>
    </div>

    <!-- PRODUCT AND STOCK ANALYSIS -->
    <div class="row g-3 mb-4">
      <div class="col-lg-6">
        <div class="card h-100">
          <div class="card-header">
            <div>
              <h5 class="card-title mb-0">En Çok Satan Ürünler</h5>
              <small class="text-muted">Satış adedine göre sıralama</small>
            </div>
          </div>

          <div class="card-body">
            <div v-for="(product, index) in bestSellingProducts"
              :key="product.name" class="product-ranking">
              <div class="ranking-number">{{ index + 1 }}</div>
              <div class="flex-grow-1">
                <div class="d-flex justify-content-between mb-2">
                  <strong>{{ product.name }}</strong>
                  <span class="text-muted">{{ product.quantity }} adet</span>
                </div>
                <div class="progress ranking-progress">
                  <div class="progress-bar"
                    :style="{ width: product.percentage + '%' }"></div>
                </div>
              </div>
              <div class="ranking-revenue">{{ currency(product.revenue) }}</div>
            </div>

            <div v-if="bestSellingProducts.length === 0" class="empty-state">
              Satış verisi bulunamadı.
            </div>
          </div>
        </div>
      </div>

      <div class="col-lg-6">
        <div class="card h-100">
          <div class="card-header">
            <div>
              <h5 class="card-title mb-0">Stok Durum Özeti</h5>
              <small class="text-muted">Ürünlerin mevcut stok seviyeleri</small>
            </div>
            <span class="badge bg-primary-subtle text-primary">
              {{ products.length }} Ürün
            </span>
          </div>

          <div class="card-body">
            <div class="row g-2 mb-4">
              <div class="col-4">
                <div class="stock-summary-box stock-normal">
                  <i class="pe-7s-check"></i>
                  <div class="stock-summary-count">{{ normalStockProducts.length }}</div>
                  <div class="stock-summary-label">Normal</div>
                </div>
              </div>
              <div class="col-4">
                <div class="stock-summary-box stock-low">
                  <i class="pe-7s-attention"></i>
                  <div class="stock-summary-count">{{ lowStockProducts.length }}</div>
                  <div class="stock-summary-label">Kritik</div>
                </div>
              </div>
              <div class="col-4">
                <div class="stock-summary-box stock-out">
                  <i class="pe-7s-close-circle"></i>
                  <div class="stock-summary-count">{{ outOfStockProducts.length }}</div>
                  <div class="stock-summary-label">Tükendi</div>
                </div>
              </div>
            </div>

            <div class="d-flex justify-content-between align-items-center mb-3">
              <strong class="stock-list-title">Stok Uyarıları</strong>
              <span class="small text-muted">{{ criticalStockProducts.length }} ürün</span>
            </div>

            <div v-if="criticalStockProducts.length" class="stock-alert-list">
              <div v-for="product in criticalStockProducts"
                :key="product.id ?? product.name" class="stock-alert-item">
                <div class="stock-alert-icon"
                  :class="product.stock <= 0 ? 'stock-alert-icon-out' : 'stock-alert-icon-low'">
                  <i :class="product.stock <= 0 ? 'pe-7s-close-circle' : 'pe-7s-attention'"></i>
                </div>
                <div class="flex-grow-1">
                  <strong>{{ product.name }}</strong>
                  <small class="d-block text-muted">Minimum stok: {{ product.min_stock }}</small>
                </div>
                <div class="text-end">
                  <strong :class="product.stock <= 0 ? 'text-danger' : 'text-warning'">
                    {{ product.stock }}
                  </strong>
                  <small class="d-block text-muted">Mevcut stok</small>
                </div>
              </div>
            </div>

            <div v-else class="stock-empty-state">
              <i class="pe-7s-check-circle"></i>
              <span>Stok uyarısı bulunmuyor.</span>
              <small>Tüm ürünlerin stok seviyesi normal.</small>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- SALES TABLE -->
    <div class="card">
      <div class="card-header">
        <div>
          <h5 class="card-title mb-0">Satış Raporu</h5>
          <small class="text-muted">Sipariş bazında satış detayları</small>
        </div>
        <span class="badge bg-primary">{{ filteredOrders.length }} Kayıt</span>
      </div>

      <div class="card-body">
        <div class="table-responsive">
          <table class="table table-hover align-middle">
            <thead>
              <tr>
                <th>Sipariş No</th>
                <th>Müşteri</th>
                <th>Tarih</th>
                <th>Ürün Adedi</th>
                <th>Ödeme Durumu</th>
                <th>Sipariş Durumu</th>
                <th class="text-end">Tutar</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="order in filteredOrders" :key="order.id">
                <td><strong class="text-primary">{{ order.orderNo }}</strong></td>
                <td>{{ order.customer }}</td>
                <td>{{ formatDate(order.date) }}</td>
                <td>{{ getQuantity(order) }}</td>
                <td>
                  <span class="badge"
                    :class="order.payment === 'paid'
                      ? 'bg-success-subtle text-success'
                      : order.payment === 'refunded'
                        ? 'bg-secondary-subtle text-secondary'
                        : 'bg-warning-subtle text-warning-emphasis'">
                    {{ order.payment === 'paid' ? 'Ödendi' : order.payment === 'refunded' ? 'İade Edildi' : 'Bekliyor' }}
                  </span>
                </td>
                <td>
                  <span class="badge" :class="statusClass(order.status)">
                    {{ statusLabel(order.status) }}
                  </span>
                </td>
                <td class="text-end fw-semibold">{{ currency(order.total) }}</td>
              </tr>

              <tr v-if="filteredOrders.length === 0">
                <td colspan="7" class="text-center text-muted py-5">
                  Bu tarih aralığında iptal edilmemiş sipariş bulunamadı.
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import {
  ref,
  computed,
  onMounted,
  onBeforeUnmount,
  nextTick,
  watch
} from 'vue'

import { useInventoryStore } from '../stores'
import Chart from 'chart.js/auto'

const inventoryStore = useInventoryStore()

const orders = computed(() => inventoryStore.orders || [])
const products = computed(() => inventoryStore.products || [])

function mapOrder(order) {
  return {
    id: order.id,
    orderNo: order.order_no ?? order.orderNo,
    customer: order.customer_name ?? order.customer,
    email: order.customer_email ?? order.email ?? '',
    phone: order.customer_phone ?? order.phone ?? '',
    date: (order.created_at ?? order.date ?? '').slice(0, 10),
    status: order.status,
    payment: order.payment_status ?? order.payment,
    total: Number(order.total_amount ?? order.total ?? 0),
    items: (order.items || []).map(item => ({
      productId: item.product_id ?? item.productId,
      name: item.product_name ?? item.name,
      price: Number(item.unit_price ?? item.price ?? 0),
      quantity: Number(item.quantity ?? 0),
      category: item.category
    }))
  }
}

// STOCK STATUS
const normalStockProducts = computed(() =>
  products.value.filter(product => {
    const stock = Number(product.stock || 0)
    const minStock = Number(product.min_stock || 0)
    return stock > 0 && stock > minStock
  })
)

const lowStockProducts = computed(() =>
  products.value.filter(product => {
    const stock = Number(product.stock || 0)
    const minStock = Number(product.min_stock || 0)
    return stock > 0 && minStock > 0 && stock <= minStock
  })
)

const outOfStockProducts = computed(() =>
  products.value.filter(product => Number(product.stock || 0) <= 0)
)

const criticalStockProducts = computed(() =>
  [...outOfStockProducts.value, ...lowStockProducts.value]
    .sort((a, b) => Number(a.stock || 0) - Number(b.stock || 0))
)

// DATE FILTERS
const startDate = ref('2026-12-01')
const endDate = ref('2026-12-31')
const appliedStart = ref(startDate.value)
const appliedEnd = ref(endDate.value)

// CHART REFERENCES
const salesChartCanvas = ref(null)
const categoryChartCanvas = ref(null)

let salesChart = null
let categoryChart = null

// FILTERED ORDERS
const filteredOrders = computed(() =>
  orders.value.filter(order => {
    if (order.status === 'cancelled') return false

    const date = order.date || ''

    if (appliedStart.value && date < appliedStart.value) return false
    if (appliedEnd.value && date > appliedEnd.value) return false

    return true
  })
)

// STATISTICS
const totalSales = computed(() =>
  filteredOrders.value.reduce(
    (sum, order) => sum + Number(order.total || 0), 0
  )
)

const totalOrders = computed(() => filteredOrders.value.length)

const totalItemsSold = computed(() =>
  filteredOrders.value.reduce(
    (sum, order) => sum + getQuantity(order), 0
  )
)

const averageOrder = computed(() =>
  totalOrders.value ? totalSales.value / totalOrders.value : 0
)

// BEST SELLING PRODUCTS
const bestSellingProducts = computed(() => {
  const productMap = {}

  filteredOrders.value.forEach(order => {
    ;(order.items || []).forEach(item => {
      const name = item.name || 'İsimsiz ürün'

      if (!productMap[name]) {
        productMap[name] = {
          name,
          quantity: 0,
          revenue: 0
        }
      }

      productMap[name].quantity += Number(item.quantity || 0)
      productMap[name].revenue +=
        Number(item.quantity || 0) * Number(item.price || 0)
    })
  })

  const result = Object.values(productMap)
    .sort((a, b) => b.quantity - a.quantity)
    .slice(0, 5)

  const max = Math.max(1, ...result.map(item => item.quantity))

  return result.map(item => ({
    ...item,
    percentage: (item.quantity / max) * 100
  }))
})

// CATEGORY SALES
const categorySales = computed(() => {
  const categoryMap = {}

  filteredOrders.value.forEach(order => {
    ;(order.items || []).forEach(item => {
      const matchingProduct = products.value.find(
        product =>
          product.id === item.productId ||
          product.name === item.name
      )

      const category =
        item.category ||
        matchingProduct?.category_name ||
        matchingProduct?.category?.name ||
        'Diğer'

      categoryMap[category] =
        (categoryMap[category] || 0) + Number(item.quantity || 0)
    })
  })

  return Object.entries(categoryMap).map(([name, quantity]) => ({
    name,
    quantity
  }))
})

// MONTHLY SALES
const monthlySales = computed(() => {
  const labels = []
  const revenue = []
  const counts = []

  const end = appliedEnd.value || new Date().toISOString().slice(0, 10)
  const baseDate = new Date(`${end}T00:00:00`)

  for (let i = 5; i >= 0; i--) {
    const date = new Date(
      baseDate.getFullYear(),
      baseDate.getMonth() - i,
      1
    )

    const year = date.getFullYear()
    const month = date.getMonth()

    labels.push(
      date.toLocaleDateString('tr-TR', { month: 'short', year: '2-digit' })
    )

    const monthlyOrders = filteredOrders.value.filter(order => {
      if (!order.date) return false

      const orderDate = new Date(`${order.date}T00:00:00`)

      return (
        orderDate.getFullYear() === year &&
        orderDate.getMonth() === month
      )
    })

    revenue.push(
      monthlyOrders.reduce(
        (sum, order) => sum + Number(order.total || 0), 0
      )
    )

    counts.push(monthlyOrders.length)
  }

  return { labels, revenue, counts }
})

// FORMATTING
function currency(value) {
  return new Intl.NumberFormat('tr-TR', {
    style: 'currency',
    currency: 'TRY',
    maximumFractionDigits: 2
  }).format(Number(value || 0))
}

function formatDate(value) {
  if (!value) return '-'
  return new Date(`${value}T00:00:00`).toLocaleDateString('tr-TR')
}

function getQuantity(order) {
  return (order.items || []).reduce(
    (sum, item) => sum + Number(item.quantity || 0), 0
  )
}

function statusLabel(status) {
  const labels = {
    pending: 'Bekliyor',
    processing: 'Hazırlanıyor',
    shipped: 'Kargoya Verildi',
    delivered: 'Teslim Edildi',
    cancelled: 'İptal Edildi'
  }

  return labels[status] || status
}

function statusClass(status) {
  const classes = {
    pending: 'bg-warning-subtle text-warning-emphasis',
    processing: 'bg-info-subtle text-info',
    shipped: 'bg-primary-subtle text-primary',
    delivered: 'bg-success-subtle text-success',
    cancelled: 'bg-danger-subtle text-danger'
  }

  return classes[status] || 'bg-secondary'
}

// DATE ACTIONS
function applyFilter() {
  if (
    startDate.value &&
    endDate.value &&
    startDate.value > endDate.value
  ) {
    window.alert('Başlangıç tarihi bitiş tarihinden sonra olamaz.')
    return
  }

  appliedStart.value = startDate.value
  appliedEnd.value = endDate.value
}

function resetFilter() {
  startDate.value = ''
  endDate.value = ''
  appliedStart.value = ''
  appliedEnd.value = ''
}

// CREATE CHARTS
function createCharts() {
  if (salesChart) {
    salesChart.destroy()
    salesChart = null
  }

  if (categoryChart) {
    categoryChart.destroy()
    categoryChart = null
  }

  const monthly = monthlySales.value

  // SALES CHART
  if (salesChartCanvas.value) {
    salesChart = new Chart(salesChartCanvas.value, {
      type: 'bar',
      data: {
        labels: monthly.labels,
        datasets: [
          {
            type: 'bar',
            label: 'Satış Tutarı (₺)',
            data: monthly.revenue,
            backgroundColor: 'rgba(54, 112, 230, 0.75)',
            borderRadius: 6,
            yAxisID: 'y'
          },
          {
            type: 'line',
            label: 'Sipariş Sayısı',
            data: monthly.counts,
            borderColor: '#1cc88a',
            backgroundColor: '#1cc88a',
            tension: 0.35,
            yAxisID: 'y1'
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
        plugins: {
          legend: {
            display: true,
            position: 'bottom'
          }
        },
        scales: {
          y: {
            beginAtZero: true,
            title: {
              display: true,
              text: 'Satış (₺)'
            }
          },
          y1: {
            beginAtZero: true,
            position: 'right',
            grid: {
              drawOnChartArea: false
            },
            ticks: {
              precision: 0
            },
            title: {
              display: true,
              text: 'Sipariş'
            }
          }
        }
      }
    })
  }

  // CATEGORY CHART
  if (categoryChartCanvas.value) {
    const categories = categorySales.value
    const hasSales = categories.length > 0

    categoryChart = new Chart(categoryChartCanvas.value, {
      type: 'doughnut',
      data: {
        labels: hasSales
          ? categories.map(item => item.name)
          : ['Henüz satış yok'],
        datasets: [{
          data: hasSales
            ? categories.map(item => item.quantity)
            : [1],
          backgroundColor: hasSales
            ? ['#4e73df', '#1cc88a', '#36b9cc', '#f6c343', '#e74a3b']
            : ['#e9ecef'],
          borderWidth: 2,
          borderColor: '#fff'
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '62%',
        plugins: {
          legend: {
            display: true,
            position: 'bottom',
            labels: {
              usePointStyle: true,
              padding: 15
            }
          },
          tooltip: {
            enabled: hasSales
          }
        }
      }
    })
  }
}

// REFRESH CHARTS
async function refreshCharts() {
  await nextTick()
  createCharts()
}

// CSV EXPORT
function exportCSV() {
  const header = [
    'Sipariş No',
    'Müşteri',
    'Tarih',
    'Ürün Adedi',
    'Ödeme',
    'Durum',
    'Tutar'
  ]

  const rows = filteredOrders.value.map(order => [
    order.orderNo,
    order.customer,
    order.date,
    getQuantity(order),
    order.payment === 'paid' ? 'Ödendi' : 'Bekliyor',
    statusLabel(order.status),
    Number(order.total || 0).toFixed(2)
  ])

  const csv = [header, ...rows]
    .map(row =>
      row.map(value =>
        `"${String(value ?? '').replace(/"/g, '""')}"`
      ).join(';')
    )
    .join('\n')

  const blob = new Blob(['\uFEFF' + csv], {
    type: 'text/csv;charset=utf-8;'
  })

  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')

  link.href = url
  link.download = 'stockflow-satis-raporu.csv'
  link.click()

  URL.revokeObjectURL(url)
}

// PRINT
function printReport() {
  window.print()
}

// WATCHERS
watch(
  [appliedStart, appliedEnd],
  refreshCharts
)

watch(
  [orders, products],
  refreshCharts,
  { deep: true }
)

// LIFECYCLE
onMounted(async () => {
  await Promise.all([
    inventoryStore.fetchOrders(),
    inventoryStore.fetchProducts()
  ])

  inventoryStore.orders = inventoryStore.orders.map(mapOrder)

  await refreshCharts()
})

onBeforeUnmount(() => {
  if (salesChart) salesChart.destroy()
  if (categoryChart) categoryChart.destroy()
})
</script>

<style scoped>
.reports-page {
  padding-bottom: 25px;
}

.card {
  border: 1px solid #edf0f4;
  border-radius: 10px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.025);
}

.card-header {
  background: #fff;
  padding: 18px 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid #edf0f4;
  gap: 12px;
}

.card-title {
  font-size: 15px;
  font-weight: 600;
  color: #343a40;
}

.filter-card .card-body {
  padding: 20px;
}

.form-label {
  font-size: 12px;
  font-weight: 600;
  color: #5c6572;
}

.form-control {
  font-size: 13px;
  border-color: #e1e5eb;
}

.filter-info {
  font-size: 12px;
  color: #697586;
  background: #f5f8ff;
  border-radius: 6px;
  padding: 10px 12px;
}

.report-stat-card {
  height: 100%;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.report-stat-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.06);
}

.stat-label {
  color: #7b8493;
  font-size: 13px;
  margin-bottom: 8px;
}

.stat-value {
  font-size: 23px;
  font-weight: 700;
  color: #343a40;
  margin-bottom: 5px;
}

.stat-description {
  color: #9aa2ad;
  font-size: 11px;
}

.stat-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 25px;
  flex-shrink: 0;
}

.chart-container {
  height: 310px;
  min-height: 310px;
  position: relative;
}

.chart-container canvas {
  display: block;
  width: 100% !important;
  height: 100% !important;
}

.product-ranking {
  display: flex;
  align-items: center;
  gap: 13px;
  margin-bottom: 25px;
}

.product-ranking:last-child {
  margin-bottom: 0;
}

.ranking-number {
  width: 30px;
  height: 30px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #edf2ff;
  color: #4169c5;
  font-weight: 700;
  font-size: 12px;
  flex-shrink: 0;
}

.product-ranking strong {
  font-size: 12px;
  color: #49515d;
}

.product-ranking .text-muted {
  font-size: 11px;
}

.ranking-progress {
  height: 7px;
  border-radius: 20px;
  background: #edf0f4;
}

.ranking-progress .progress-bar {
  background: #4e73df;
  border-radius: 20px;
}

/* STOCK STATUS */
.stock-summary-box {
  border-radius: 9px;
  padding: 13px 5px;
  text-align: center;
  height: 100%;
}

.stock-summary-box > i {
  font-size: 22px;
}

.stock-summary-count {
  font-size: 23px;
  font-weight: 700;
  margin-top: 5px;
}

.stock-summary-label {
  font-size: 11px;
  font-weight: 600;
  margin-top: 2px;
}

.stock-normal {
  background: #eaf7ef;
  color: #218653;
}

.stock-low {
  background: #fff5e5;
  color: #c48416;
}

.stock-out {
  background: #fdecec;
  color: #d64b4b;
}

.stock-list-title {
  font-size: 13px;
  color: #49515d;
}

.stock-alert-list {
  max-height: 190px;
  overflow-y: auto;
}

.stock-alert-item {
  display: flex;
  align-items: center;
  gap: 11px;
  padding: 11px 0;
  border-bottom: 1px solid #f0f2f5;
}

.stock-alert-item:last-child {
  border-bottom: 0;
}

.stock-alert-item strong {
  font-size: 12px;
  color: #49515d;
}

.stock-alert-item small {
  font-size: 10px;
}

.stock-alert-icon {
  width: 34px;
  height: 34px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  flex-shrink: 0;
}

.stock-alert-icon-low {
  background: #fff5e5;
  color: #c48416;
}

.stock-alert-icon-out {
  background: #fdecec;
  color: #d64b4b;
}

.stock-empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 22px 10px;
  color: #218653;
  gap: 5px;
}

.stock-empty-state i {
  font-size: 28px;
}

.stock-empty-state span {
  font-size: 13px;
  font-weight: 600;
}

.stock-empty-state small {
  font-size: 11px;
  color: #8a929e;
}

.table thead th {
  color: #7b8493;
  font-size: 12px;
  font-weight: 600;
  text-transform: uppercase;
  white-space: nowrap;
  background: #fafbfc;
}

.table tbody td {
  font-size: 13px;
  color: #555f6d;
}

.empty-state {
  text-align: center;
  color: #8a929e;
  font-size: 13px;
  padding: 35px 10px;
}

@media (max-width: 768px) {
  .stat-value {
    font-size: 20px;
  }

  .chart-container {
    height: 260px;
    min-height: 260px;
  }
}

@media print {
  .page-title-actions,
  .filter-card,
  .btn {
    display: none !important;
  }

  .card {
    break-inside: avoid;
    box-shadow: none;
  }
}
</style>
