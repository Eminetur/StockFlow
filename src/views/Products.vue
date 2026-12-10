
<template>
  <div class="products-page">

    <!-- PAGE HEADER -->
    <div class="app-page-title">
      <div class="page-title-wrapper">
        <div class="page-title-heading">
          <div>
            Ürün Yönetimi
            <div class="page-title-subheading">
              Ürünlerinizi, stok miktarlarını ve fiyat bilgilerini yönetin.
            </div>
          </div>
        </div>

        <div class="page-title-actions">
          <button class="btn btn-primary" @click="openAddModal">
            <i class="pe-7s-plus btn-icon-wrapper"></i>
            Yeni Ürün Ekle
          </button>
        </div>
      </div>
    </div>

    <!-- STATISTICS -->
    <div class="row">
      <div class="col-md-6 col-xl-3">
        <div class="card mb-3 widget-content">
          <div class="widget-content-wrapper">
            <div class="widget-content-left">
              <div class="widget-heading">Toplam Ürün</div>
              <div class="widget-subheading">Kayıtlı ürün sayısı</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-primary">
                {{ products.length }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card mb-3 widget-content">
          <div class="widget-content-wrapper">
            <div class="widget-content-left">
              <div class="widget-heading">Toplam Stok</div>
              <div class="widget-subheading">Tüm ürünlerin miktarı</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-success">
                {{ totalStock }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card mb-3 widget-content">
          <div class="widget-content-wrapper">
            <div class="widget-content-left">
              <div class="widget-heading">Kritik Stok</div>
              <div class="widget-subheading">Minimum seviyenin altında</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-danger">
                {{ lowStockCount }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card mb-3 widget-content">
          <div class="widget-content-wrapper">
            <div class="widget-content-left">
              <div class="widget-heading">Stok Değeri</div>
              <div class="widget-subheading">Tahmini toplam değer</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-info stock-value">
                {{ formatCurrency(totalValue) }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- CHARTS -->
    <div class="row">

      <div class="col-lg-4">
        <div class="main-card mb-3 card chart-card">
          <div class="card-header">
            <div class="card-header-title">Kategori Dağılımı</div>
          </div>
          <div class="card-body">
            <div class="chart-container">
              <canvas ref="categoryCanvas"></canvas>
            </div>
            <div class="chart-description">
              Ürünlerin kategorilere göre dağılımı
            </div>
          </div>
        </div>
      </div>

      <div class="col-lg-4">
        <div class="main-card mb-3 card chart-card">
          <div class="card-header">
            <div class="card-header-title">Ürün Bazında Stok</div>
          </div>
          <div class="card-body">
            <div class="chart-container">
              <canvas ref="stockCanvas"></canvas>
            </div>
            <div class="chart-description">
              En yüksek stok miktarına sahip ürünler
            </div>
          </div>
        </div>
      </div>

      <div class="col-lg-4">
        <div class="main-card mb-3 card chart-card">
          <div class="card-header">
            <div class="card-header-title">Stok Durumu</div>
          </div>
          <div class="card-body">
            <div class="chart-container">
              <canvas ref="statusCanvas"></canvas>
            </div>
            <div class="chart-description">
              Normal, kritik ve tükenen ürünler
            </div>
          </div>
        </div>
      </div>

    </div>

    <!-- PRODUCT TABLE -->
    <div class="main-card mb-3 card">
      <div class="card-header">
        <div class="card-header-title">
          Ürün Listesi
          <span class="product-count">
            {{ filteredProducts.length }} ürün
          </span>
        </div>

        <div class="btn-actions-pane-right">
          <button
            class="btn btn-outline-primary btn-sm"
            @click="resetFilters"
          >
            Filtreleri Temizle
          </button>
        </div>
      </div>

      <div class="card-body">

        <!-- FILTERS -->
        <div class="row mb-4">
          <div class="col-md-5 mb-2">
            <div class="search-wrapper">
              <i class="pe-7s-search"></i>
              <input
                v-model="searchQuery"
                type="text"
                class="form-control"
                placeholder="Ürün adı veya SKU ara..."
              />
            </div>
          </div>

          <div class="col-md-3 mb-2">
            <select
              v-model="selectedCategory"
              class="form-control"
            >
              <option value="">Tüm Kategoriler</option>
              <option
                v-for="category in categories"
                :key="category.id"
                :value="String(category.id)"
              >
                {{ category.name }}
              </option>
            </select>
          </div>

          <div class="col-md-3 mb-2">
            <select
              v-model="selectedStatus"
              class="form-control"
            >
              <option value="">Tüm Stok Durumları</option>
              <option value="normal">Stokta</option>
              <option value="low">Kritik Stok</option>
              <option value="out">Stok Tükendi</option>
            </select>
          </div>
        </div>

        <!-- TABLE -->
        <div class="table-responsive">
          <table class="table table-hover align-middle">
            <thead>
              <tr>
                <th>ÜRÜN</th>
                <th>SKU</th>
                <th>KATEGORİ</th>
                <th>FİYAT</th>
                <th>STOK</th>
                <th>DURUM</th>
                <th class="text-center">İŞLEMLER</th>
              </tr>
            </thead>

            <tbody>
              <tr v-for="product in filteredProducts" :key="product.id">
                <td>
                  <div class="product-name">
                    {{ product.name }}
                  </div>
                  <small class="text-muted">
                    {{ product.description }}
                  </small>
                </td>

                <td>
                  <span class="sku-badge">
                    {{ product.sku }}
                  </span>
                </td>

                <td>{{ getCategoryName(product.category_id) }}</td>

                <td class="font-weight-bold">
                  {{ formatCurrency(product.price) }}
                </td>

                <td>
                  <strong>{{ product.stock }}</strong>
                  <small class="text-muted">
                    {{ product.unit }}
                  </small>
                </td>

                <td>
                  <span
                    class="badge"
                    :class="{
                      'badge-success': getStatus(product) === 'normal',
                      'badge-warning': getStatus(product) === 'low',
                      'badge-danger': getStatus(product) === 'out'
                    }"
                  >
                    {{ getStatusLabel(product) }}
                  </span>
                </td>

                <td class="text-center">
                  <button
                    class="btn btn-sm btn-outline-primary mr-1"
                    title="Düzenle"
                    @click="openEditModal(product)"
                  >
                    <i class="pe-7s-pen"></i>
                  </button>

                  <button
                    class="btn btn-sm btn-outline-danger"
                    title="Pasife al"
                    @click="deleteProduct(product)"
                  >
                    <i class="pe-7s-trash"></i>
                  </button>
                </td>
              </tr>

              <tr v-if="filteredProducts.length === 0">
                <td colspan="7" class="text-center py-5">
                  <i class="pe-7s-search empty-icon"></i>
                  <h5>
                    {{ loading ? 'Ürünler yükleniyor...' : 'Ürün bulunamadı' }}
                  </h5>
                  <p class="text-muted">
                    Arama veya filtre kriterlerinizi değiştirebilirsiniz.
                  </p>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="table-footer">
          Gösterilen ürün: {{ filteredProducts.length }}
        </div>
      </div>
    </div>

    <!-- ADD / EDIT MODAL -->
    <div
      v-if="showModal"
      class="modal-backdrop-custom"
      @click.self="closeModal"
    >
      <div class="product-modal">

        <div class="product-modal-header">
          <div>
            <h5>
              {{ editingProduct ? 'Ürünü Düzenle' : 'Yeni Ürün Ekle' }}
            </h5>
            <p>Ürün bilgilerini aşağıdan doldurun.</p>
          </div>

          <button class="modal-close" @click="closeModal">
            ×
          </button>
        </div>

        <form @submit.prevent="saveProduct">
          <div class="product-modal-body">

            <div class="form-group">
              <label>Ürün Adı *</label>
              <input
                v-model.trim="form.name"
                type="text"
                class="form-control"
                placeholder="Örn. MacBook Pro"
                required
              />
            </div>

            <div class="form-row">
              <div class="form-group col-md-6">
                <label>SKU / Stok Kodu *</label>
                <input
                  v-model.trim="form.sku"
                  type="text"
                  class="form-control"
                  placeholder="PRD-001"
                  required
                />
              </div>

              <div class="form-group col-md-6">
                <label>Kategori *</label>
                <select
                  v-model="form.category_id"
                  class="form-control"
                  required
                >
                  <option :value="null" disabled>
                    Kategori seçin
                  </option>

                  <option
                    v-for="category in categories"
                    :key="category.id"
                    :value="category.id"
                  >
                    {{ category.name }}
                  </option>
                </select>
              </div>
            </div>

            <div class="form-group">
              <label>Açıklama</label>
              <textarea
                v-model.trim="form.description"
                class="form-control"
                rows="2"
                placeholder="Ürün hakkında kısa açıklama..."
              ></textarea>
            </div>

            <div class="form-row">
              <div class="form-group col-md-4">
                <label>Birim Fiyat (₺) *</label>
                <input
                  v-model.number="form.price"
                  type="number"
                  min="0"
                  step="0.01"
                  class="form-control"
                  required
                />
              </div>

              <div class="form-group col-md-4">
                <label>Stok Miktarı *</label>
                <input
                  v-model.number="form.stock"
                  type="number"
                  min="0"
                  class="form-control"
                  :disabled="!!editingProduct"
                  required
                />
                <small v-if="editingProduct" class="text-muted">
                  Mevcut stok, stok hareketleri ekranından değiştirilir.
                </small>
              </div>

              <div class="form-group col-md-4">
                <label>Minimum Stok *</label>
                <input
                  v-model.number="form.min_stock"
                  type="number"
                  min="0"
                  class="form-control"
                  required
                />
              </div>
            </div>

            <div class="form-group">
              <label>Ölçü Birimi</label>
              <select v-model="form.unit" class="form-control">
                <option value="Adet">Adet</option>
                <option value="Kg">Kilogram</option>
                <option value="Litre">Litre</option>
                <option value="Kutu">Kutu</option>
                <option value="Paket">Paket</option>
              </select>
            </div>

            <div v-if="!editingProduct" class="form-group">
              <label>Başlangıç Stok Deposu</label>
              <select
                v-model="form.warehouse_id"
                class="form-control"
                :required="Number(form.stock) > 0"
              >
                <option :value="null">
                  Depo seçin
                </option>

                <option
                  v-for="warehouse in warehouses"
                  :key="warehouse.id"
                  :value="warehouse.id"
                >
                  {{ warehouse.name }}
                </option>
              </select>
              <small class="text-muted">
                Başlangıç stoğu girecekseniz depo seçmeniz gerekir.
              </small>
            </div>

            <div v-if="formError" class="alert alert-danger">
              {{ formError }}
            </div>
          </div>

          <div class="product-modal-footer">
            <button
              type="button"
              class="btn btn-light"
              @click="closeModal"
              :disabled="saving"
            >
              İptal
            </button>

            <button
              type="submit"
              class="btn btn-primary"
              :disabled="saving"
            >
              {{
                saving
                  ? 'Kaydediliyor...'
                  : editingProduct
                    ? 'Değişiklikleri Kaydet'
                    : 'Ürünü Kaydet'
              }}
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- FEEDBACK -->
    <div v-if="toastMessage" class="product-toast">
      {{ toastMessage }}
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

import api from '../services/api'
import Chart from 'chart.js/auto'
// ==========================================
// API DATA
// ==========================================

const products = ref([])
const categories = ref([])
const warehouses = ref([])

const loading = ref(false)
const saving = ref(false)

async function loadProducts() {
  loading.value = true

  try {
    const [
      productsResponse,
      categoriesResponse,
      warehousesResponse
    ] = await Promise.all([
      api.get('/products/'),
      api.get('/categories/'),
      api.get('/warehouses/')
    ])

    products.value = productsResponse.data
    categories.value = categoriesResponse.data
    warehouses.value = warehousesResponse.data

  } catch (error) {
    console.error('Veriler yüklenemedi:', error)

    showToast(
      error.response?.data?.detail ||
      'Veriler yüklenirken hata oluştu.'
    )
  } finally {
    loading.value = false
  }
}

function getCategoryName(categoryId) {
  return categories.value.find(
    category => category.id === categoryId
  )?.name || 'Kategorisiz'
}

// ==========================================
// FILTERS
// ==========================================

const searchQuery = ref('')
const selectedCategory = ref('')
const selectedStatus = ref('')

// ==========================================
// MODAL
// ==========================================

const showModal = ref(false)
const editingProduct = ref(null)
const formError = ref('')
const toastMessage = ref('')

const emptyForm = () => ({
  name: '',
  sku: '',
  category_id: null,
  description: '',
  price: 0,
  stock: 0,
  min_stock: 5,
  unit: 'Adet',
  warehouse_id: null
})

const form = ref(emptyForm())

// ==========================================
// CHART REFERENCES
// ==========================================

const categoryCanvas = ref(null)
const stockCanvas = ref(null)
const statusCanvas = ref(null)

let categoryChart = null
let stockChart = null
let statusChart = null

// ==========================================
// COMPUTED STATISTICS
// ==========================================

const totalStock = computed(() =>
  products.value.reduce(
    (total, product) => total + Number(product.stock || 0),
    0
  )
)

const lowStockCount = computed(() =>
  products.value.filter(
    product => getStatus(product) === 'low'
  ).length
)

const totalValue = computed(() =>
  products.value.reduce(
    (total, product) =>
      total +
      Number(product.price || 0) * Number(product.stock || 0),
    0
  )
)

// ==========================================
// FILTERED PRODUCTS
// ==========================================

const filteredProducts = computed(() => {
  return products.value.filter(product => {
    const query = searchQuery.value.toLocaleLowerCase('tr-TR')

    const matchesSearch =
      (product.name || '').toLocaleLowerCase('tr-TR').includes(query) ||
      (product.sku || '').toLocaleLowerCase('tr-TR').includes(query)

    const matchesCategory =
      !selectedCategory.value ||
      product.category_id === Number(selectedCategory.value)

    const matchesStatus =
      !selectedStatus.value ||
      getStatus(product) === selectedStatus.value

    return matchesSearch && matchesCategory && matchesStatus
  })
})

// ==========================================
// STOCK STATUS
// ==========================================

function getStatus(product) {
  const stock = Number(product.stock || 0)
  const minStock = Number(product.min_stock || 0)

  if (stock === 0) return 'out'
  if (stock <= minStock) return 'low'

  return 'normal'
}

function getStatusLabel(product) {
  const status = getStatus(product)

  if (status === 'out') return 'Stok Tükendi'
  if (status === 'low') return 'Kritik Stok'

  return 'Stokta'
}

// ==========================================
// FORMAT
// ==========================================

function formatCurrency(value) {
  return new Intl.NumberFormat('tr-TR', {
    style: 'currency',
    currency: 'TRY',
    maximumFractionDigits: 2
  }).format(Number(value || 0))
}

// ==========================================
// CHART CONFIGURATION
// ==========================================

const chartColors = [
  '#3f6ad8',
  '#16aaff',
  '#f7b924',
  '#3ac47d',
  '#d92550',
  '#794c8a'
]

function chartOptions() {
  return {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'bottom',
        labels: {
          usePointStyle: true,
          padding: 18,
          font: {
            size: 11
          }
        }
      }
    }
  }
}

// ==========================================
// CHART 1: CATEGORY DISTRIBUTION
// ==========================================

function renderCategoryChart() {
  if (!categoryCanvas.value) return

  const categoryCounts = categories.value.map(category =>
    products.value.filter(
      product => product.category_id === category.id
    ).length
  )

  categoryChart?.destroy()

  categoryChart = new Chart(categoryCanvas.value, {
    type: 'doughnut',
    data: {
      labels: categories.value.map(category => category.name),
      datasets: [{
        data: categoryCounts,
        backgroundColor: categories.value.map(
          (_, index) => chartColors[index % chartColors.length]
        ),
        borderWidth: 0,
        hoverOffset: 8
      }]
    },
    options: {
      ...chartOptions(),
      cutout: '68%'
    }
  })
}

// ==========================================
// CHART 2: PRODUCT STOCK QUANTITIES
// ==========================================

function renderStockChart() {
  if (!stockCanvas.value) return

  const sortedProducts = [...products.value]
    .sort((a, b) => Number(b.stock) - Number(a.stock))
    .slice(0, 6)

  stockChart?.destroy()

  stockChart = new Chart(stockCanvas.value, {
    type: 'bar',
    data: {
      labels: sortedProducts.map(product => product.name),
      datasets: [{
        label: 'Stok Miktarı',
        data: sortedProducts.map(product => product.stock),
        backgroundColor: '#3f6ad8',
        borderRadius: 5,
        maxBarThickness: 35
      }]
    },
    options: {
      ...chartOptions(),
      indexAxis: 'y',
      plugins: {
        legend: {
          display: false
        }
      },
      scales: {
        x: {
          beginAtZero: true,
          ticks: {
            precision: 0
          }
        },
        y: {
          grid: {
            display: false
          }
        }
      }
    }
  })
}

// ==========================================
// CHART 3: STOCK STATUS
// ==========================================

function renderStatusChart() {
  if (!statusCanvas.value) return

  const normalCount = products.value.filter(
    product => getStatus(product) === 'normal'
  ).length

  const lowCount = products.value.filter(
    product => getStatus(product) === 'low'
  ).length

  const outCount = products.value.filter(
    product => getStatus(product) === 'out'
  ).length

  statusChart?.destroy()

  statusChart = new Chart(statusCanvas.value, {
    type: 'pie',
    data: {
      labels: [
        'Normal Stok',
        'Kritik Stok',
        'Stok Tükendi'
      ],
      datasets: [{
        data: [
          normalCount,
          lowCount,
          outCount
        ],
        backgroundColor: [
          '#3ac47d',
          '#f7b924',
          '#d92550'
        ],
        borderWidth: 0,
        hoverOffset: 8
      }]
    },
    options: chartOptions()
  })
}

// ==========================================
// RENDER ALL CHARTS
// ==========================================

function renderAllCharts() {
  renderCategoryChart()
  renderStockChart()
  renderStatusChart()
}

watch(
  [products, categories],
  async () => {
    await nextTick()
    renderAllCharts()
  },
  { deep: true }
)

onMounted(async () => {
  await loadProducts()
  await nextTick()
  renderAllCharts()
})

onBeforeUnmount(() => {
  categoryChart?.destroy()
  stockChart?.destroy()
  statusChart?.destroy()
})

// ==========================================
// MODAL OPERATIONS
// ==========================================

function openAddModal() {
  editingProduct.value = null
  form.value = emptyForm()
  formError.value = ''
  showModal.value = true
}

function openEditModal(product) {
  editingProduct.value = product

  form.value = {
    name: product.name,
    sku: product.sku,
    category_id: product.category_id,
    description: product.description || '',
    price: Number(product.price || 0),
    stock: Number(product.stock || 0),
    min_stock: Number(product.min_stock || 0),
    unit: product.unit || 'Adet',
    warehouse_id: null
  }

  formError.value = ''
  showModal.value = true
}

function closeModal() {
  if (saving.value) return

  showModal.value = false
  formError.value = ''
}

// ==========================================
// SAVE PRODUCT
// ==========================================

async function saveProduct() {
  formError.value = ''

  if (
    !form.value.name ||
    !form.value.sku ||
    !form.value.category_id
  ) {
    formError.value = 'Lütfen zorunlu alanları doldurun.'
    return
  }

  if (
    !Number.isFinite(Number(form.value.price)) ||
    !Number.isFinite(Number(form.value.min_stock)) ||
    Number(form.value.price) < 0 ||
    Number(form.value.min_stock) < 0 ||
    Number(form.value.stock) < 0
  ) {
    formError.value = 'Fiyat ve stok değerleri negatif olamaz.'
    return
  }

  const initialStock = Number(form.value.stock || 0)

  if (
    !editingProduct.value &&
    initialStock > 0 &&
    !form.value.warehouse_id
  ) {
    formError.value = 'Başlangıç stoğu için bir depo seçmelisiniz.'
    return
  }

  const payload = {
    name: form.value.name,
    sku: form.value.sku,
    category_id: Number(form.value.category_id),
    description: form.value.description || null,
    price: Number(form.value.price),
    stock: editingProduct.value
      ? Number(editingProduct.value.stock)
      : 0,
    min_stock: Number(form.value.min_stock),
    unit: form.value.unit
  }

  saving.value = true

  try {
    if (editingProduct.value) {
      await api.put(
        `/products/${editingProduct.value.id}`,
        payload
      )

      await loadProducts()

      showToast('Ürün başarıyla güncellendi.')

    } else {
      const response = await api.post('/products/', payload)

      const newProduct = response.data

      if (initialStock > 0) {
        try {
          await api.post(
            `/warehouses/${form.value.warehouse_id}/stocks`,
            {
              product_id: newProduct.id,
              quantity: initialStock
            }
          )
        } catch (stockError) {
          await loadProducts()

          formError.value =
            'Ürün kaydedildi ancak başlangıç stoğu eklenemedi: ' +
            (stockError.response?.data?.detail || stockError.message)

          return
        }
      }

      await loadProducts()

      showToast('Yeni ürün başarıyla eklendi.')
    }

    showModal.value = false

  } catch (error) {
    console.error('Ürün kaydedilemedi:', error)

    formError.value =
      error.response?.data?.detail ||
      'Ürün kaydedilirken bir hata oluştu.'

  } finally {
    saving.value = false
  }
}

// ==========================================
// DELETE PRODUCT
// ==========================================

async function deleteProduct(product) {
  const approved = window.confirm(
    `"${product.name}" ürününü pasife almak istediğinize emin misiniz?`
  )

  if (!approved) return

  try {
    await api.delete(`/products/${product.id}`)

    await loadProducts()

    showToast('Ürün başarıyla pasife alındı.')

  } catch (error) {
    console.error('Ürün pasife alınamadı:', error)

    showToast(
      error.response?.data?.detail ||
      'Ürün pasife alınırken hata oluştu.'
    )
  }
}

// ==========================================
// FILTER OPERATIONS
// ==========================================

function resetFilters() {
  searchQuery.value = ''
  selectedCategory.value = ''
  selectedStatus.value = ''
}

// ==========================================
// NOTIFICATIONS
// ==========================================

let toastTimer = null

function showToast(message) {
  toastMessage.value = message

  window.clearTimeout(toastTimer)

  toastTimer = window.setTimeout(() => {
    toastMessage.value = ''
  }, 3000)
}

onBeforeUnmount(() => {
  window.clearTimeout(toastTimer)
})
</script>

<style scoped>
.products-page {
  position: relative;
}

.stock-value {
  font-size: 21px !important;
}

.product-count {
  margin-left: 10px;
  font-size: 12px;
  color: #777;
  font-weight: normal;
}

/* CHARTS */

.chart-card {
  height: 100%;
}

.chart-container {
  position: relative;
  height: 235px;
  width: 100%;
}

.chart-description {
  text-align: center;
  color: #999;
  font-size: 12px;
  margin-top: 15px;
}

/* PRODUCT TABLE */

.product-name {
  font-weight: 600;
  color: #343a40;
}

.sku-badge {
  background: #f1f3f5;
  padding: 5px 8px;
  border-radius: 4px;
  font-size: 12px;
  color: #495057;
}

.search-wrapper {
  position: relative;
}

.search-wrapper i {
  position: absolute;
  left: 12px;
  top: 11px;
  font-size: 18px;
  color: #777;
  z-index: 2;
}

.search-wrapper input {
  padding-left: 38px;
}

.table th {
  font-size: 11px;
  color: #777;
  font-weight: 700;
  white-space: nowrap;
}

.table td {
  vertical-align: middle;
}

.table-footer {
  border-top: 1px solid #eee;
  padding-top: 15px;
  color: #777;
  font-size: 13px;
}

.empty-icon {
  font-size: 42px;
  color: #adb5bd;
  margin-bottom: 12px;
}

.badge-success {
  background-color: #d9f3e5;
  color: #18794e;
}

.badge-warning {
  background-color: #fff0c2;
  color: #956500;
}

.badge-danger {
  background-color: #ffe0e0;
  color: #b42318;
}

/* MODAL */

.modal-backdrop-custom {
  position: fixed;
  inset: 0;
  z-index: 1050;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 20px;
  overflow-y: auto;
}

.product-modal {
  background: #fff;
  width: 100%;
  max-width: 650px;
  border-radius: 8px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
  max-height: 90vh;
  overflow-y: auto;
}

.product-modal-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  padding: 22px 25px;
  border-bottom: 1px solid #eee;
}

.product-modal-header h5 {
  margin-bottom: 5px;
  font-weight: 700;
}

.product-modal-header p {
  margin: 0;
  color: #888;
  font-size: 13px;
}

.modal-close {
  border: none;
  background: none;
  font-size: 28px;
  color: #777;
  cursor: pointer;
}

.product-modal-body {
  padding: 25px;
}

.product-modal-body label {
  font-weight: 600;
  font-size: 13px;
  margin-bottom: 7px;
}

.product-modal-footer {
  padding: 18px 25px;
  border-top: 1px solid #eee;
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

/* TOAST */

.product-toast {
  position: fixed;
  right: 25px;
  bottom: 25px;
  z-index: 1200;
  background: #263b5e;
  color: #fff;
  padding: 14px 22px;
  border-radius: 6px;
  box-shadow: 0 5px 20px rgba(0, 0, 0, 0.2);
}

@media (max-width: 768px) {
  .product-modal {
    max-height: 95vh;
  }

  .product-modal-body {
    padding: 18px;
  }

  .chart-container {
    height: 220px;
  }
}
</style>
