
<template>
  <div class="orders-page">
    <!-- Page Header -->
    <div class="app-page-title">
      <div class="page-title-wrapper">
        <div class="page-title-heading">
          <div>
            Sipariş Yönetimi
            <div class="page-title-subheading">
              Siparişleri oluştur, takip et ve yönet
            </div>
          </div>
        </div>

        <div class="page-title-actions">
          <button class="btn btn-primary" @click="openCreateModal">
            <i class="pe-7s-plus me-1"></i>
            Yeni Sipariş Oluştur
          </button>
        </div>
      </div>
    </div>

    <!-- Statistics -->
    <div class="row g-3 mb-4">
      <div class="col-md-6 col-xl-3">
        <div class="card stat-card">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center">
              <div>
                <div class="stat-label">Toplam Sipariş</div>
                <div class="stat-value">{{ totalOrders }}</div>
<div class="stat-description">Tüm siparişlerin toplam tutarı</div>              </div>
              <div class="stat-icon bg-primary-subtle text-primary">
                <i class="pe-7s-cart"></i>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card stat-card">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center">
              <div>
                <div class="stat-label">Bekleyen Siparişler</div>
                <div class="stat-value">{{ pendingOrders }}</div>
                <div class="stat-description">İşlem bekliyor</div>
              </div>
              <div class="stat-icon bg-warning-subtle text-warning">
                <i class="pe-7s-clock"></i>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card stat-card">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center">
              <div>
                <div class="stat-label">Tamamlanan Siparişler</div>
                <div class="stat-value">{{ deliveredOrders }}</div>
                <div class="stat-description">Teslim edildi</div>
              </div>
              <div class="stat-icon bg-success-subtle text-success">
                <i class="pe-7s-check"></i>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card stat-card">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center">
              <div>
                <div class="stat-label">Toplam Sipariş Tutarı</div>
                <div class="stat-value">{{ formatCurrency(totalRevenue) }}</div>
                <div class="stat-description">İptal edilenler hariç</div>
              </div>
              <div class="stat-icon bg-info-subtle text-info">
                <i class="pe-7s-cash"></i>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Charts -->
    <div class="row g-3 mb-4">
      <div class="col-lg-7">
        <div class="card h-100">
          <div class="card-header">
            <div>
              <h5 class="card-title mb-0">Aylık Sipariş Analizi</h5>
              <small class="text-muted">Son 6 ayın sipariş sayıları</small>
            </div>
          </div>
          <div class="card-body chart-container">
            <canvas ref="monthlyChartCanvas"></canvas>
          </div>
        </div>
      </div>

      <div class="col-lg-5">
        <div class="card h-100">
          <div class="card-header">
            <div>
              <h5 class="card-title mb-0">Sipariş Durumları</h5>
              <small class="text-muted">Siparişlerin mevcut durum dağılımı</small>
            </div>
          </div>
          <div class="card-body chart-container">
            <canvas ref="statusChartCanvas"></canvas>
          </div>
        </div>
      </div>
    </div>

    <!-- Orders Table -->
    <div class="card">
      <div class="card-header">
        <div>
          <h5 class="card-title mb-0">Sipariş Listesi</h5>
          <small class="text-muted">Tüm siparişleri buradan yönetebilirsin</small>
        </div>
        <span class="badge bg-primary">
          {{ filteredOrders.length }} Sipariş
        </span>
      </div>

      <div class="card-body">
        <!-- Filters -->
        <div class="row g-3 mb-4">
          <div class="col-md-5">
            <div class="input-group">
              <span class="input-group-text">
                <i class="pe-7s-search"></i>
              </span>
              <input
                v-model="searchQuery"
                type="text"
                class="form-control"
                placeholder="Sipariş no veya müşteri ara..."
              />
            </div>
          </div>

          <div class="col-md-3">
            <select v-model="statusFilter" class="form-select">
              <option value="">Tüm Durumlar</option>
              <option value="pending">Bekliyor</option>
              <option value="processing">Hazırlanıyor</option>
              <option value="shipped">Kargoya Verildi</option>
              <option value="delivered">Teslim Edildi</option>
              <option value="cancelled">İptal Edildi</option>
            </select>
          </div>

          <div class="col-md-3">
            <select v-model="dateFilter" class="form-select">
              <option value="">Tüm Tarihler</option>
              <option value="today">Bugün</option>
              <option value="week">Son 7 Gün</option>
              <option value="month">Son 30 Gün</option>
            </select>
          </div>

          <div class="col-md-1">
            <button
              class="btn btn-light border w-100"
              title="Filtreleri temizle"
              @click="clearFilters"
            >
              <i class="pe-7s-refresh"></i>
            </button>
          </div>
        </div>

        <!-- Table -->
        <div class="table-responsive">
          <table class="table table-hover align-middle">
            <thead>
              <tr>
                <th>Sipariş No</th>
                <th>Müşteri</th>
                <th>Ürün</th>
                <th>Tarih</th>
                <th>Tutar</th>
                <th>Ödeme</th>
                <th>Sipariş Durumu</th>
                <th class="text-end">İşlemler</th>
              </tr>
            </thead>

            <tbody>
              <tr v-for="order in filteredOrders" :key="order.id">
                <td>
                  <strong class="text-primary">{{ order.orderNo }}</strong>
                </td>

                <td>
                  <div class="fw-semibold">{{ order.customer }}</div>
                  <small class="text-muted">{{ order.email }}</small>
                </td>

                <td>
                  <span>{{ order.items.length }} ürün çeşidi</span>
                  <small class="d-block text-muted">
                    {{ getTotalQuantity(order) }} adet
                  </small>
                </td>

                <td>{{ formatDate(order.date) }}</td>

                <td class="fw-semibold">
                  {{ formatCurrency(order.total) }}
                </td>

                <td>
                  <span
                    class="badge"
                    :class="paymentClass(order.payment)"
                  >
                    {{ paymentLabel(order.payment) }}
                  </span>
                </td>

                <td>
                  <select
                    :value="order.status"
                    class="form-select form-select-sm status-select"
                    :class="statusClass(order.status)"
                    @change="changeStatus(order.id, $event.target.value)"
                  >
                    <option value="pending">Bekliyor</option>
                    <option value="processing">Hazırlanıyor</option>
                    <option value="shipped">Kargoya Verildi</option>
                    <option value="delivered">Teslim Edildi</option>
                    <option value="cancelled">İptal Edildi</option>
                  </select>
                </td>

                <td class="text-end">
                  <button
                    class="btn btn-sm btn-light border me-1"
                    title="Sipariş detayları"
                    @click="openDetails(order)"
                  >
                    <i class="pe-7s-look"></i>
                  </button>

                  <button
                    class="btn btn-sm btn-light border text-danger"
                    title="Siparişi sil"
                    @click="deleteOrder(order.id)"
                  >
                    <i class="pe-7s-trash"></i>
                  </button>
                </td>
              </tr>

              <tr v-if="filteredOrders.length === 0">
                <td colspan="8" class="text-center py-5 text-muted">
                  <i class="pe-7s-search d-block empty-icon"></i>
                  Aradığın kriterlere uygun sipariş bulunamadı.
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="text-muted small mt-3">
          Toplam {{ filteredOrders.length }} kayıt gösteriliyor.
        </div>
      </div>
    </div>

    <!-- Create Order Modal -->
    <div
      v-if="showCreateModal"
      class="custom-modal-backdrop"
      @click.self="closeCreateModal"
    >
      <div class="custom-modal">
        <div class="modal-heading">
          <div>
            <h5 class="mb-1">Yeni Sipariş Oluştur</h5>
            <small class="text-muted">Müşteri ve sipariş bilgilerini gir</small>
          </div>
          <button class="btn-close" @click="closeCreateModal"></button>
        </div>

        <form @submit.prevent="createOrder">
          <div class="modal-content-area">
            <h6 class="section-heading">Müşteri Bilgileri</h6>

            <div class="row g-3">
              <div class="col-md-6">
                <label class="form-label">Müşteri Adı *</label>
                <input
                  v-model.trim="form.customer"
                  type="text"
                  class="form-control"
                  placeholder="Ad Soyad"
                />
              </div>

              <div class="col-md-6">
                <label class="form-label">E-posta *</label>
                <input
                  v-model.trim="form.email"
                  type="email"
                  class="form-control"
                  placeholder="ornek@mail.com"
                />
              </div>

              <div class="col-md-6">
                <label class="form-label">Telefon</label>
                <input
                  v-model.trim="form.phone"
                  type="tel"
                  class="form-control"
                  placeholder="05XX XXX XX XX"
                />
              </div>

              <div class="col-md-6">
                <label class="form-label">Ödeme Yöntemi</label>
                <select v-model="form.payment" class="form-select">
                  <option value="paid">Ödendi</option>
                  <option value="pending">Ödeme Bekliyor</option>
                </select>
              </div>

              <div class="col-12">
                <label class="form-label">Teslimat Adresi *</label>
                <textarea
                  v-model.trim="form.address"
                  class="form-control"
                  rows="2"
                  placeholder="Teslimat adresini gir..."
                ></textarea>
              </div>
            </div>

            <hr class="my-4" />
            
<div class="mb-3">
  <label class="form-label">Siparişin Çıkacağı Depo *</label>
  <select v-model="form.warehouseId" class="form-select">
    <option value="">Depo seçiniz</option>
    <option
      v-for="warehouse in warehouses"
      :key="warehouse.id"
      :value="String(warehouse.id)"
    >
      {{ warehouse.name }}
    </option>
  </select>
</div>

            <h6 class="section-heading">Sipariş Ürünleri</h6>

            <div class="row g-3 align-items-end">
              <div class="col-md-7">
                <label class="form-label">Ürün *</label>
                <select v-model="form.productId" class="form-select">
                  <option value="">Ürün seçiniz</option>
                  <option
                    v-for="product in availableProducts"
                    :key="product.id"
                    :value="String(product.id)"
                  >
                    {{ product.name }} — {{ formatCurrency(product.price) }}
                  </option>
                </select>
              </div>

              <div class="col-md-3">
                <label class="form-label">Adet *</label>
                <input
                  v-model.number="form.quantity"
                  type="number"
                  min="1"
                  class="form-control"
                />
              </div>

              <div class="col-md-2">
                <button
                  type="button"
                  class="btn btn-outline-primary w-100"
                  @click="addProductToOrder"
                >
                  Ekle
                </button>
              </div>
            </div>

            <div class="table-responsive mt-3" v-if="form.items.length">
              <table class="table table-sm align-middle">
                <thead>
                  <tr>
                    <th>Ürün</th>
                    <th>Fiyat</th>
                    <th>Adet</th>
                    <th>Tutar</th>
                    <th></th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="(item, index) in form.items" :key="item.productId">
                    <td>{{ item.name }}</td>
                    <td>{{ formatCurrency(item.price) }}</td>
                    <td>{{ item.quantity }}</td>
                    <td>{{ formatCurrency(item.price * item.quantity) }}</td>
                    <td class="text-end">
                      <button
                        type="button"
                        class="btn btn-sm btn-light text-danger"
                        @click="removeProductFromOrder(index)"
                      >
                        <i class="pe-7s-trash"></i>
                      </button>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>

            <div v-else class="empty-products mt-3">
              Henüz siparişe ürün eklenmedi.
            </div>

            <div class="order-total-box mt-3">
              <span>Sipariş Toplamı</span>
              <strong>{{ formatCurrency(formTotal) }}</strong>
            </div>

            <div class="mt-3">
              <label class="form-label">Sipariş Notu</label>
              <textarea
                v-model.trim="form.note"
                class="form-control"
                rows="2"
                placeholder="Varsa sipariş notunu gir..."
              ></textarea>
            </div>
          </div>

          <div class="modal-footer-area">
            <button
              type="button"
              class="btn btn-light border"
              @click="closeCreateModal"
            >
              Vazgeç
            </button>
            <button type="submit" class="btn btn-primary">
              Siparişi Oluştur
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- Order Detail Modal -->
    <div
      v-if="selectedOrder"
      class="custom-modal-backdrop"
      @click.self="selectedOrder = null"
    >
      <div class="custom-modal detail-modal">
        <div class="modal-heading">
          <div>
            <h5 class="mb-1">Sipariş Detayı</h5>
            <small class="text-muted">{{ selectedOrder.orderNo }}</small>
          </div>
          <button class="btn-close" @click="selectedOrder = null"></button>
        </div>

        <div class="modal-content-area">
          <div class="detail-summary">
            <div>
              <small class="text-muted d-block">Sipariş Tarihi</small>
              <strong>{{ formatDate(selectedOrder.date) }}</strong>
            </div>
            <div>
              <small class="text-muted d-block">Sipariş Durumu</small>
              <span
                class="badge"
                :class="statusBadgeClass(selectedOrder.status)"
              >
                {{ statusLabel(selectedOrder.status) }}
              </span>
            </div>
            <div>
              <small class="text-muted d-block">Ödeme Durumu</small>
              <span
                class="badge"
                :class="paymentClass(selectedOrder.payment)"
              >
                {{ paymentLabel(selectedOrder.payment) }}
              </span>
            </div>
          </div>

          <h6 class="section-heading mt-4">Müşteri Bilgileri</h6>
          <div class="detail-info">
            <div><span>Ad Soyad</span><strong>{{ selectedOrder.customer }}</strong></div>
            <div><span>E-posta</span><strong>{{ selectedOrder.email }}</strong></div>
            <div><span>Telefon</span><strong>{{ selectedOrder.phone || '-' }}</strong></div>
            <div><span>Adres</span><strong>{{ selectedOrder.address }}</strong></div>
          </div>

          <h6 class="section-heading mt-4">Sipariş Ürünleri</h6>
          <div class="table-responsive">
            <table class="table table-sm align-middle">
              <thead>
                <tr>
                  <th>Ürün</th>
                  <th>Adet</th>
                  <th>Birim Fiyat</th>
                  <th>Tutar</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="item in selectedOrder.items" :key="item.productId">
                  <td>{{ item.name }}</td>
                  <td>{{ item.quantity }}</td>
                  <td>{{ formatCurrency(item.price) }}</td>
                  <td>{{ formatCurrency(item.price * item.quantity) }}</td>
                </tr>
              </tbody>
            </table>
          </div>

          <div class="order-total-box mt-3">
            <span>Genel Toplam</span>
            <strong>{{ formatCurrency(selectedOrder.total) }}</strong>
          </div>

          <div v-if="selectedOrder.note" class="mt-3">
            <label class="form-label fw-semibold">Sipariş Notu</label>
            <p class="text-muted mb-0">{{ selectedOrder.note }}</p>
          </div>
        </div>

        <div class="modal-footer-area">
          <button class="btn btn-light border" @click="selectedOrder = null">
            Kapat
          </button>
        </div>
      </div>
    </div>

    <!-- Toast -->
    <transition name="toast">
      <div v-if="toastMessage" class="custom-toast">
        <i class="pe-7s-check"></i>
        {{ toastMessage }}
      </div>
    </transition>
  </div>
</template>


<script setup>
import {
  ref,
  computed,
  onMounted,
  onBeforeUnmount,
  watch,
  nextTick
} from 'vue'

import { useInventoryStore } from '../stores'
import api from '@/services/api'
import Chart from 'chart.js/auto'

const inventoryStore = useInventoryStore()

const products = computed(() => inventoryStore.products)
const orders = computed({
  get: () => inventoryStore.orders,
  set: value => {
    inventoryStore.orders = value
  }
})

const warehouses = computed(() =>
  inventoryStore.warehouses.filter(item => item.status === 'active')
)

// API verisini ekranın kullandığı biçime dönüştürür.
function mapOrder(order) {
  return {
    id: order.id,
    orderNo: order.order_no,
    customer: order.customer_name,
    email: order.customer_email || '',
    phone: order.customer_phone || '',
    address: '',
    date: order.created_at
      ? order.created_at.slice(0, 10)
      : '',
    status: order.status,
    payment: order.payment_status,
    warehouseId: order.warehouse_id,
    items: (order.items || []).map(item => ({
      productId: item.product_id,
      name: item.product_name,
      price: Number(item.unit_price),
      quantity: Number(item.quantity)
    })),
    total: Number(order.total_amount),
    note: order.notes || ''
  }
}

// Filtreler
const searchQuery = ref('')
const statusFilter = ref('')
const dateFilter = ref('')

// Pencereler
const showCreateModal = ref(false)
const selectedOrder = ref(null)
const toastMessage = ref('')

const monthlyChartCanvas = ref(null)
const statusChartCanvas = ref(null)

let monthlyChart = null
let statusChart = null
let toastTimer = null

const emptyForm = () => ({
  customer: '',
  email: '',
  phone: '',
  address: '',
  payment: 'paid',
  warehouseId: '',
  productId: '',
  quantity: 1,
  items: [],
  note: ''
})

const form = ref(emptyForm())

// İstatistikler
const totalOrders = computed(() => orders.value.length)

const pendingOrders = computed(() =>
  orders.value.filter(order => order.status === 'pending').length
)

const deliveredOrders = computed(() =>
  orders.value.filter(order => order.status === 'delivered').length
)

const totalRevenue = computed(() =>
  orders.value.reduce(
    (sum, order) => sum + Number(order.total || 0),
    0
  )
)

const formTotal = computed(() =>
  form.value.items.reduce(
    (sum, item) => sum + item.price * item.quantity,
    0
  )
)

const availableProducts = computed(() =>
  products.value.filter(product => Number(product.stock) > 0)
)

// Filtrelenmiş siparişler
const filteredOrders = computed(() => {
  let result = [...orders.value]

  if (searchQuery.value.trim()) {
    const query = searchQuery.value.toLocaleLowerCase('tr')

    result = result.filter(order =>
      (order.orderNo || '').toLocaleLowerCase('tr').includes(query) ||
      (order.customer || '').toLocaleLowerCase('tr').includes(query) ||
      (order.email || '').toLocaleLowerCase('tr').includes(query)
    )
  }

  if (statusFilter.value) {
    result = result.filter(order => order.status === statusFilter.value)
  }

  if (dateFilter.value) {
    const now = new Date()
    const today = new Date(
      now.getFullYear(),
      now.getMonth(),
      now.getDate()
    )

    result = result.filter(order => {
      if (!order.date) return false

      const orderDate = new Date(`${order.date}T00:00:00`)
      const diff = Math.floor(
        (today - orderDate) / (1000 * 60 * 60 * 24)
      )

      if (dateFilter.value === 'today') return diff === 0
      if (dateFilter.value === 'week') return diff >= 0 && diff <= 7
      if (dateFilter.value === 'month') return diff >= 0 && diff <= 30

      return true
    })
  }

  return result.sort((a, b) =>
    (b.date || '').localeCompare(a.date || '')
  )
})

// Grafik verileri
const statusCounts = computed(() => [
  orders.value.filter(order => order.status === 'pending').length,
  orders.value.filter(order => order.status === 'processing').length,
  orders.value.filter(order => order.status === 'shipped').length,
  orders.value.filter(order => order.status === 'delivered').length,
  orders.value.filter(order => order.status === 'cancelled').length
])

const monthlyCounts = computed(() => {
  const months = []
  const counts = []

  for (let i = 5; i >= 0; i--) {
    const date = new Date()
    date.setDate(1)
    date.setMonth(date.getMonth() - i)

    const year = date.getFullYear()
    const month = date.getMonth()

    months.push(
      date.toLocaleDateString('tr-TR', { month: 'short' })
    )

    counts.push(
      orders.value.filter(order => {
        if (!order.date) return false

        const orderDate = new Date(`${order.date}T00:00:00`)

        return (
          orderDate.getFullYear() === year &&
          orderDate.getMonth() === month
        )
      }).length
    )
  }

  return { months, counts }
})

// Biçimlendirme
function formatCurrency(value) {
  return new Intl.NumberFormat('tr-TR', {
    style: 'currency',
    currency: 'TRY',
    maximumFractionDigits: 2
  }).format(Number(value) || 0)
}

function formatDate(date) {
  if (!date) return '-'

  return new Date(`${date}T00:00:00`).toLocaleDateString('tr-TR')
}

function getTotalQuantity(order) {
  return (order.items || []).reduce(
    (sum, item) => sum + Number(item.quantity || 0),
    0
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
    pending: 'status-pending',
    processing: 'status-processing',
    shipped: 'status-shipped',
    delivered: 'status-delivered',
    cancelled: 'status-cancelled'
  }

  return classes[status] || ''
}

function statusBadgeClass(status) {
  const classes = {
    pending: 'bg-warning-subtle text-warning-emphasis',
    processing: 'bg-info-subtle text-info-emphasis',
    shipped: 'bg-primary-subtle text-primary',
    delivered: 'bg-success-subtle text-success',
    cancelled: 'bg-danger-subtle text-danger'
  }

  return classes[status] || 'bg-secondary'
}

function paymentLabel(payment) {
  const labels = {
    paid: 'Ödendi',
    pending: 'Bekliyor',
    failed: 'Başarısız',
    refunded: 'İade Edildi'
  }

  return labels[payment] || payment
}

function paymentClass(payment) {
  if (payment === 'paid') return 'bg-success-subtle text-success'
  if (payment === 'refunded') return 'bg-info-subtle text-info'
  if (payment === 'failed') return 'bg-danger-subtle text-danger'

  return 'bg-warning-subtle text-warning-emphasis'
}

// Bildirim
function showToast(message) {
  toastMessage.value = message

  if (toastTimer) clearTimeout(toastTimer)

  toastTimer = setTimeout(() => {
    toastMessage.value = ''
  }, 3000)
}

function clearFilters() {
  searchQuery.value = ''
  statusFilter.value = ''
  dateFilter.value = ''
}

// Sipariş penceresi
function openCreateModal() {
  form.value = emptyForm()
  showCreateModal.value = true
}

function closeCreateModal() {
  showCreateModal.value = false
}

// Ürün ekleme
function addProductToOrder() {
  const product = products.value.find(
    item => Number(item.id) === Number(form.value.productId)
  )

  const quantity = Number(form.value.quantity)

  if (!product) {
    showToast('Lütfen bir ürün seç.')
    return
  }

  if (!Number.isInteger(quantity) || quantity < 1) {
    showToast('Geçerli bir adet gir.')
    return
  }

  const existing = form.value.items.find(
    item => Number(item.productId) === Number(product.id)
  )

  const requestedQuantity = (existing?.quantity || 0) + quantity

  if (requestedQuantity > Number(product.stock)) {
    showToast(`Toplam stok yetersiz. Mevcut stok: ${product.stock}`)
    return
  }

  if (existing) {
    existing.quantity += quantity
  } else {
    form.value.items.push({
      productId: product.id,
      name: product.name,
      price: Number(product.price) || 0,
      quantity
    })
  }

  form.value.productId = ''
  form.value.quantity = 1

  showToast('Ürün siparişe eklendi.')
}

function removeProductFromOrder(index) {
  form.value.items.splice(index, 1)
}

// PostgreSQL'e yeni sipariş kaydet
async function createOrder() {
  if (
    !form.value.customer ||
    !form.value.email ||
    !form.value.warehouseId
  ) {
    showToast('Müşteri bilgilerini ve depoyu seçmelisin.')
    return
  }

  if (!form.value.items.length) {
    showToast('Siparişe en az bir ürün eklemelisin.')
    return
  }

  try {
    const payload = {
      order_no: `ORD-${Date.now()}`,
      customer_name: form.value.customer,
      customer_phone: form.value.phone || null,
      customer_email: form.value.email || null,
      warehouse_id: Number(form.value.warehouseId),
      status: 'pending',
      payment_status: form.value.payment,
      notes: form.value.note || null,
      items: form.value.items.map(item => ({
        product_id: Number(item.productId),
        quantity: Number(item.quantity)
      }))
    }

    const response = await api.post('/orders/', payload)

    const savedOrder = mapOrder(response.data)

    orders.value = [
      savedOrder,
      ...orders.value.filter(item => item.id !== savedOrder.id)
    ]

    await Promise.all([
      inventoryStore.fetchProducts(),
      inventoryStore.fetchWarehouses(),
      inventoryStore.fetchMovements()
    ])

    closeCreateModal()
    showToast('Sipariş PostgreSQL veritabanına kaydedildi.')
  } catch (error) {
    console.error('Sipariş oluşturulamadı:', error)

    const detail = error.response?.data?.detail

    showToast(
      typeof detail === 'string'
        ? detail
        : 'Sipariş oluşturulamadı. Stok ve depo bilgilerini kontrol et.'
    )
  }
}

// Sipariş durumunu PostgreSQL'de güncelle
async function changeStatus(id, newStatus) {
  const order = orders.value.find(item => item.id === id)

  if (!order) return

  const oldStatus = order.status

  try {
    const response = await api.patch(`/orders/${id}/status`, {
      status: newStatus
    })

    const updatedOrder = mapOrder(response.data)

    orders.value = orders.value.map(item =>
      item.id === id ? updatedOrder : item
    )

    if (newStatus === 'cancelled') {
      await Promise.all([
        inventoryStore.fetchProducts(),
        inventoryStore.fetchWarehouses(),
        inventoryStore.fetchMovements()
      ])
    }

    showToast(
      `Sipariş durumu "${statusLabel(newStatus)}" olarak güncellendi.`
    )
  } catch (error) {
    console.error('Sipariş durumu güncellenemedi:', error)

    // Hata durumunda eski durumu koru.
    order.status = oldStatus

    const detail = error.response?.data?.detail

    showToast(
      typeof detail === 'string'
        ? detail
        : 'Sipariş durumu güncellenemedi.'
    )
  }
}

function openDetails(order) {
  selectedOrder.value = order
}

// PostgreSQL'den sipariş sil
async function deleteOrder(id) {
  const order = orders.value.find(item => item.id === id)

  if (!order) return

  const confirmed = window.confirm(
    `${order.orderNo} numaralı siparişi veritabanından silmek istediğine emin misin?`
  )

  if (!confirmed) return

  try {
    await api.delete(`/orders/${id}`)

    orders.value = orders.value.filter(item => item.id !== id)

    if (selectedOrder.value?.id === id) {
      selectedOrder.value = null
    }

    await Promise.all([
      inventoryStore.fetchProducts(),
      inventoryStore.fetchWarehouses(),
      inventoryStore.fetchMovements()
    ])

    showToast('Sipariş veritabanından silindi.')
  } catch (error) {
    console.error('Sipariş silinemedi:', error)

    const detail = error.response?.data?.detail

    showToast(
      typeof detail === 'string'
        ? detail
        : 'Sipariş silinemedi.'
    )
  }
}

// Grafikler
function createCharts() {
  if (monthlyChart) monthlyChart.destroy()
  if (statusChart) statusChart.destroy()

  if (monthlyChartCanvas.value) {
    const monthly = monthlyCounts.value

    monthlyChart = new Chart(monthlyChartCanvas.value, {
      type: 'bar',
      data: {
        labels: monthly.months,
        datasets: [{
          label: 'Sipariş Sayısı',
          data: monthly.counts,
          backgroundColor: 'rgba(59, 130, 246, 0.7)',
          borderRadius: 7,
          maxBarThickness: 42
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false }
        },
        scales: {
          y: {
            beginAtZero: true,
            ticks: { precision: 0 }
          }
        }
      }
    })
  }

  if (statusChartCanvas.value) {
    statusChart = new Chart(statusChartCanvas.value, {
      type: 'doughnut',
      data: {
        labels: [
          'Bekliyor',
          'Hazırlanıyor',
          'Kargoya Verildi',
          'Teslim Edildi',
          'İptal Edildi'
        ],
        datasets: [{
          data: statusCounts.value,
          backgroundColor: [
            '#f6c343',
            '#36b9cc',
            '#4e73df',
            '#1cc88a',
            '#e74a3b'
          ],
          borderWidth: 2,
          borderColor: '#ffffff'
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        cutout: '65%',
        plugins: {
          legend: {
            position: 'bottom',
            labels: {
              usePointStyle: true,
              padding: 16
            }
          }
        }
      }
    })
  }
}

watch(
  () => [statusCounts.value, monthlyCounts.value],
  async () => {
    await nextTick()
    createCharts()
  },
  { deep: true }
)

onMounted(async () => {
  await Promise.all([
    inventoryStore.fetchOrders(),
    inventoryStore.fetchWarehouses(),
    inventoryStore.fetchProducts()
  ])

  // API yanıtını ekranın kullandığı biçime dönüştür.
  orders.value = inventoryStore.orders.map(mapOrder)

  await nextTick()
  createCharts()
})

onBeforeUnmount(() => {
  if (monthlyChart) monthlyChart.destroy()
  if (statusChart) statusChart.destroy()
  if (toastTimer) clearTimeout(toastTimer)
})
</script>


<style scoped>
.orders-page {
  padding-bottom: 25px;
}

.stat-card {
  border: 1px solid #edf0f4;
  border-radius: 10px;
  height: 100%;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.stat-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.06);
}

.stat-label {
  color: #7b8493;
  font-size: 13px;
  margin-bottom: 8px;
}

.stat-value {
  font-size: 25px;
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
  gap: 12px;
  border-bottom: 1px solid #edf0f4;
}

.card-title {
  font-size: 15px;
  font-weight: 600;
  color: #343a40;
}

.chart-container {
  height: 290px;
  position: relative;
}

.table thead th {
  color: #7b8493;
  font-size: 12px;
  font-weight: 600;
  text-transform: uppercase;
  white-space: nowrap;
  background: #fafbfc;
  border-bottom-width: 1px;
}

.table tbody td {
  font-size: 13px;
  color: #555f6d;
}

.table tbody tr:last-child td {
  border-bottom: 0;
}

.status-select {
  min-width: 145px;
  font-size: 12px;
  font-weight: 600;
  border-radius: 6px;
}

.status-pending {
  color: #9a6b00;
  background-color: #fff8e5;
  border-color: #f4df9f;
}

.status-processing {
  color: #087990;
  background-color: #e5f8fc;
  border-color: #b8eaf3;
}

.status-shipped {
  color: #3156a5;
  background-color: #edf2ff;
  border-color: #cdd9ff;
}

.status-delivered {
  color: #18794e;
  background-color: #e8f7ef;
  border-color: #bce7ce;
}

.status-cancelled {
  color: #b42318;
  background-color: #fff0ee;
  border-color: #f3c5c0;
}

.empty-icon {
  font-size: 35px;
  margin-bottom: 10px;
}

.custom-modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 1055;
  background: rgba(20, 30, 45, 0.55);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  overflow-y: auto;
}

.custom-modal {
  width: 100%;
  max-width: 760px;
  max-height: 92vh;
  background: #fff;
  border-radius: 12px;
  display: flex;
  flex-direction: column;
  box-shadow: 0 15px 50px rgba(0, 0, 0, 0.18);
  overflow: hidden;
}

.detail-modal {
  max-width: 680px;
}

.modal-heading {
  padding: 20px 24px;
  border-bottom: 1px solid #edf0f4;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.modal-heading h5 {
  font-weight: 600;
}

.modal-content-area {
  padding: 22px 24px;
  overflow-y: auto;
}

.modal-footer-area {
  padding: 16px 24px;
  border-top: 1px solid #edf0f4;
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

.section-heading {
  font-size: 14px;
  font-weight: 700;
  color: #343a40;
  margin-bottom: 15px;
}

.form-label {
  font-size: 12px;
  font-weight: 600;
  color: #5c6572;
}

.form-control,
.form-select {
  font-size: 13px;
  border-color: #e1e5eb;
}

.form-control:focus,
.form-select:focus {
  border-color: #86aaf5;
  box-shadow: 0 0 0 0.15rem rgba(59, 130, 246, 0.1);
}

.empty-products {
  background: #f8f9fb;
  border: 1px dashed #dce1e8;
  border-radius: 8px;
  padding: 18px;
  color: #8a929e;
  font-size: 13px;
  text-align: center;
}

.order-total-box {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px;
  border-radius: 8px;
  background: #f3f6fc;
  color: #4b5665;
  font-size: 13px;
}

.order-total-box strong {
  font-size: 19px;
  color: #3156a5;
}

.detail-summary {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 15px;
  padding: 16px;
  background: #f8f9fb;
  border-radius: 8px;
}

.detail-summary strong {
  font-size: 13px;
}

.detail-info {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 15px;
}

.detail-info div {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.detail-info span {
  font-size: 11px;
  color: #8a929e;
}

.detail-info strong {
  font-size: 13px;
  font-weight: 600;
  color: #424b57;
  overflow-wrap: anywhere;
}

.custom-toast {
  position: fixed;
  right: 25px;
  bottom: 25px;
  z-index: 1100;
  padding: 14px 20px;
  background: #202b3c;
  color: #fff;
  border-radius: 8px;
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.18);
  font-size: 13px;
}

.custom-toast i {
  color: #42d392;
  font-size: 18px;
  margin-right: 7px;
  vertical-align: middle;
}

.toast-enter-active,
.toast-leave-active {
  transition: all 0.25s ease;
}

.toast-enter-from,
.toast-leave-to {
  opacity: 0;
  transform: translateY(10px);
}

@media (max-width: 768px) {
  .stat-value {
    font-size: 21px;
  }

  .chart-container {
    height: 250px;
  }

  .detail-summary {
    grid-template-columns: 1fr;
  }

  .detail-info {
    grid-template-columns: 1fr;
  }

  .custom-modal-backdrop {
    padding: 10px;
  }

  .modal-content-area {
    padding: 18px;
  }
}
</style>
