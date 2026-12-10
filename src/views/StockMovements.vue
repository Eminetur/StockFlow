
<template>
  <div class="movements-page">

    <!-- PAGE HEADER -->
    <div class="app-page-title">
      <div class="page-title-wrapper">
        <div class="page-title-heading">
          <div>
            Stok Hareketleri
            <div class="page-title-subheading">
              Ürün girişlerini, çıkışlarını ve depo transferlerini takip edin.
            </div>
          </div>
        </div>

        <div class="page-title-actions">
          <button class="btn btn-primary" @click="openAddModal">
            <i class="pe-7s-plus btn-icon-wrapper"></i>
            Yeni Stok Hareketi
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
              <div class="widget-heading">Toplam Hareket</div>
              <div class="widget-subheading">Kayıtlı işlemler</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-primary">
                {{ movements.length }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card mb-3 widget-content">
          <div class="widget-content-wrapper">
            <div class="widget-content-left">
              <div class="widget-heading">Toplam Giriş</div>
              <div class="widget-subheading">Depoya giren ürün</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-success">
                +{{ totalIncoming.toLocaleString('tr-TR') }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card mb-3 widget-content">
          <div class="widget-content-wrapper">
            <div class="widget-content-left">
              <div class="widget-heading">Toplam Çıkış</div>
              <div class="widget-subheading">Depodan çıkan ürün</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-danger">
                -{{ totalOutgoing.toLocaleString('tr-TR') }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card mb-3 widget-content">
          <div class="widget-content-wrapper">
            <div class="widget-content-left">
              <div class="widget-heading">Transfer</div>
              <div class="widget-subheading">Depolar arası taşınan</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-info">
                {{ totalTransferred.toLocaleString('tr-TR') }}
              </div>
            </div>
          </div>
        </div>
      </div>

    </div>

    <!-- CHARTS -->
    <div class="row">

      <div class="col-lg-7">
        <div class="main-card mb-3 card">
          <div class="card-header">
            Stok Hareket Dağılımı
          </div>

          <div class="card-body">
            <div class="movement-chart">
              <canvas ref="movementCanvas"></canvas>
            </div>
          </div>
        </div>
      </div>

      <div class="col-lg-5">
        <div class="main-card mb-3 card">
          <div class="card-header">
            Hareket Türleri
          </div>

          <div class="card-body">
            <div class="movement-type-item">
              <div class="movement-type-left">
                <span class="type-dot bg-success"></span>
                <span>Stok Girişi</span>
              </div>
              <strong>{{ incomingCount }} işlem</strong>
            </div>

            <div class="movement-type-item">
              <div class="movement-type-left">
                <span class="type-dot bg-danger"></span>
                <span>Stok Çıkışı</span>
              </div>
              <strong>{{ outgoingCount }} işlem</strong>
            </div>

            <div class="movement-type-item">
              <div class="movement-type-left">
                <span class="type-dot bg-info"></span>
                <span>Depo Transferi</span>
              </div>
              <strong>{{ transferCount }} işlem</strong>
            </div>

            <div class="movement-summary">
              <div class="summary-title">Net Stok Değişimi</div>
              <div
                class="summary-value"
                :class="netChange >= 0 ? 'text-success' : 'text-danger'"
              >
                {{ netChange > 0 ? '+' : '' }}{{ netChange }}
              </div>
              <small class="text-muted">
                Transferler toplam stok miktarını değiştirmez.
              </small>
            </div>
          </div>
        </div>
      </div>

    </div>

    <!-- MOVEMENT TABLE -->
    <div class="main-card mb-3 card">

      <div class="card-header">
        <div class="card-header-title">
          Hareket Geçmişi
          <span class="movement-count">
            {{ filteredMovements.length }} işlem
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

          <div class="col-md-4 mb-2">
            <div class="search-wrapper">
              <i class="pe-7s-search"></i>
              <input
                v-model="searchQuery"
                type="text"
                class="form-control"
                placeholder="Ürün veya referans ara..."
              />
            </div>
          </div>

          <div class="col-md-3 mb-2">
            <select v-model="selectedType" class="form-control">
              <option value="">Tüm Hareketler</option>
              <option value="in">Stok Girişi</option>
              <option value="out">Stok Çıkışı</option>
              <option value="transfer">Transfer</option>
            </select>
          </div>

          <div class="col-md-3 mb-2">
            <select v-model="selectedWarehouse" class="form-control">
              <option value="">Tüm Depolar</option>
              <option
                v-for="warehouse in warehouses"
                :key="warehouse.id"
                :value="warehouse.name"
              >
                {{ warehouse.name }}
              </option>
            </select>
          </div>

        </div>

        <!-- TABLE -->
        <div class="table-responsive">
          <table class="table table-hover align-middle">

            <thead>
              <tr>
                <th>REFERANS</th>
                <th>ÜRÜN</th>
                <th>İŞLEM TÜRÜ</th>
                <th>DEPO</th>
                <th>MİKTAR</th>
                <th>İŞLEM TARİHİ</th>
                <th>İŞLEM YAPAN</th>
              </tr>
            </thead>

            <tbody>
              <tr
                v-for="movement in filteredMovements"
                :key="movement.id"
              >

                <td>
                  <span class="reference-badge">
                    {{ movement.reference }}
                  </span>
                </td>

                <td>
                  <div class="product-name">
                    {{ movement.product }}
                  </div>
                </td>

                <td>
                  <span
                    class="badge"
                    :class="movement.type === 'in'
                      ? 'badge-success'
                      : movement.type === 'out'
                        ? 'badge-danger'
                        : 'badge-info'"
                  >
                    {{ typeLabel(movement.type) }}
                  </span>
                </td>

                <td>
                  <div>{{ movement.warehouse }}</div>
                  <small
                    v-if="movement.destination"
                    class="text-muted"
                  >
                    → {{ movement.destination }}
                  </small>
                </td>

                <td>
                  <strong
                    :class="movement.type === 'in'
                      ? 'text-success'
                      : movement.type === 'out'
                        ? 'text-danger'
                        : 'text-info'"
                  >
                    {{ movement.type === 'in'
                      ? '+'
                      : movement.type === 'out'
                        ? '-'
                        : '' }}{{ movement.quantity }}
                  </strong>
                </td>

                <td>{{ formatDate(movement.date) }}</td>

                <td>{{ movement.user }}</td>

              </tr>

              <tr v-if="filteredMovements.length === 0">
                <td colspan="7" class="text-center py-5">
                  <i class="pe-7s-refresh-2 empty-icon"></i>
                  <h5>Hareket bulunamadı</h5>
                  <p class="text-muted">
                    Filtre kriterlerinizi değiştirebilirsiniz.
                  </p>
                </td>
              </tr>

            </tbody>
          </table>
        </div>

        <div class="table-footer">
          Gösterilen işlem: {{ filteredMovements.length }}
        </div>

      </div>
    </div>

    <!-- ADD MOVEMENT MODAL -->
    <div
      v-if="showModal"
      class="modal-backdrop-custom"
      @click.self="closeModal"
    >
      <div class="movement-modal">

        <div class="movement-modal-header">
          <div>
            <h5>Yeni Stok Hareketi</h5>
            <p>Gerçekleştirmek istediğiniz stok işlemini seçin.</p>
          </div>

          <button class="modal-close" @click="closeModal">
            ×
          </button>
        </div>

        <form @submit.prevent="saveMovement">

          <div class="movement-modal-body">

            <div class="form-group">
              <label>Hareket Türü *</label>
              <select v-model="form.type" class="form-control">
                <option value="in">Stok Girişi</option>
                <option value="out">Stok Çıkışı</option>
                <option value="transfer">Depo Transferi</option>
              </select>
            </div>

            <div class="form-group">
              <label>Ürün *</label>
              <select
                v-model.number="form.productId"
                class="form-control"
                required
              >
                <option :value="null" disabled>Ürün seçin</option>
                <option
                  v-for="product in products"
                  :key="product.id"
                  :value="product.id"
                >
                  {{ product.name }} ({{ product.stock }} adet)
                </option>
              </select>
            </div>

            <div class="form-row">

              <div class="form-group col-md-6">
                <label>
                  {{ form.type === 'in' ? 'Giriş Deposu' : 'Kaynak Depo' }} *
                </label>
                <select
                  v-model.number="form.warehouseId"
                  class="form-control"
                  required
                >
                  <option :value="null" disabled>Depo seçin</option>
                  <option
                    v-for="warehouse in warehouses"
                    :key="warehouse.id"
                    :value="warehouse.id"
                  >
                    {{ warehouse.name }}
                  </option>
                </select>
              </div>

              <div
                v-if="form.type === 'transfer'"
                class="form-group col-md-6"
              >
                <label>Hedef Depo *</label>
                <select
                  v-model.number="form.destinationId"
                  class="form-control"
                  required
                >
                  <option :value="null" disabled>Hedef depo seçin</option>
                  <option
                    v-for="warehouse in warehouses.filter(
                      item => item.id !== form.warehouseId
                    )"
                    :key="warehouse.id"
                    :value="warehouse.id"
                  >
                    {{ warehouse.name }}
                  </option>
                </select>
              </div>

            </div>

            <div class="form-group">
              <label>Miktar *</label>
              <input
                v-model.number="form.quantity"
                type="number"
                min="1"
                class="form-control"
                placeholder="Ürün miktarı"
                required
              />
            </div>

            <div class="form-group">
              <label>Not / Açıklama</label>
              <textarea
                v-model.trim="form.note"
                class="form-control"
                rows="3"
                placeholder="İşlem açıklaması..."
              ></textarea>
            </div>

            <div
              v-if="selectedProduct"
              class="stock-info-box"
            >
              <div>
                <small>Ürün toplam stoğu</small>
                <strong>{{ selectedProduct.stock }} adet</strong>
              </div>

              <div v-if="selectedWarehouseInfo">
                <small>Seçili depodaki stok</small>
                <strong>{{ selectedWarehouseInfo.stock }} adet</strong>
              </div>
            </div>

            <div v-if="formError" class="alert alert-danger">
              {{ formError }}
            </div>

          </div>

          <div class="movement-modal-footer">

            <button
              type="button"
              class="btn btn-light"
              @click="closeModal"
            >
              İptal
            </button>

            <button type="submit" class="btn btn-primary">
              Hareketi Kaydet
            </button>

          </div>

        </form>
      </div>
    </div>

    <!-- TOAST -->
    <div v-if="toastMessage" class="movement-toast">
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

import { useInventoryStore } from '../stores'
import Chart from 'chart.js/auto'

// ==========================================
// INVENTORY STORE
// ==========================================

const inventoryStore = useInventoryStore()

const products = computed(() => inventoryStore.products)

const warehouses = computed(() => inventoryStore.warehouses)

const movements = computed({
  get: () => inventoryStore.movements,
  set: value => {
    inventoryStore.movements = value
  }
})

// ==========================================
// FILTERS
// ==========================================

const searchQuery = ref('')
const selectedType = ref('')
const selectedWarehouse = ref('')

// ==========================================
// MODAL
// ==========================================

const showModal = ref(false)
const formError = ref('')
const toastMessage = ref('')

const emptyForm = () => ({
  type: 'in',
  productId: null,
  warehouseId: null,
  destinationId: null,
  quantity: 1,
  note: ''
})

const form = ref(emptyForm())

// ==========================================
// CHART
// ==========================================

const movementCanvas = ref(null)
let movementChart = null

// ==========================================
// STATISTICS
// ==========================================

const totalIncoming = computed(() =>
  movements.value
    .filter(item => item.type === 'in')
    .reduce((total, item) => total + item.quantity, 0)
)

const totalOutgoing = computed(() =>
  movements.value
    .filter(item => item.type === 'out')
    .reduce((total, item) => total + item.quantity, 0)
)

const totalTransferred = computed(() =>
  movements.value
    .filter(item => item.type === 'transfer')
    .reduce((total, item) => total + item.quantity, 0)
)

const incomingCount = computed(() =>
  movements.value.filter(item => item.type === 'in').length
)

const outgoingCount = computed(() =>
  movements.value.filter(item => item.type === 'out').length
)

const transferCount = computed(() =>
  movements.value.filter(item => item.type === 'transfer').length
)

const netChange = computed(() =>
  totalIncoming.value - totalOutgoing.value
)

// ==========================================
// FILTERED MOVEMENTS
// ==========================================

const filteredMovements = computed(() => {
  const query = searchQuery.value.toLocaleLowerCase('tr-TR')

  return [...movements.value]
    .filter(item => {
      const matchesSearch =
        item.product.toLocaleLowerCase('tr-TR').includes(query) ||
        item.reference.toLocaleLowerCase('tr-TR').includes(query)

      const matchesType =
        !selectedType.value ||
        item.type === selectedType.value

      const matchesWarehouse =
        !selectedWarehouse.value ||
        item.warehouse === selectedWarehouse.value ||
        item.destination === selectedWarehouse.value

      return matchesSearch && matchesType && matchesWarehouse
    })
    .sort((a, b) => new Date(b.date) - new Date(a.date))
})

// ==========================================
// SELECTED PRODUCT / WAREHOUSE
// ==========================================

const selectedProduct = computed(() =>
  products.value.find(
    product => product.id === form.value.productId
  )
)

const selectedWarehouseInfo = computed(() =>
  warehouses.value.find(
    warehouse => warehouse.id === form.value.warehouseId
  )
)

// ==========================================
// LABELS AND FORMATTING
// ==========================================

function typeLabel(type) {
  if (type === 'in') return 'Stok Girişi'
  if (type === 'out') return 'Stok Çıkışı'
  return 'Depo Transferi'
}

function formatDate(date) {
  return new Intl.DateTimeFormat('tr-TR', {
    dateStyle: 'short',
    timeStyle: 'short'
  }).format(new Date(date))
}

// ==========================================
// CHART
// ==========================================

function renderChart() {
  if (!movementCanvas.value) return

  movementChart?.destroy()

  movementChart = new Chart(movementCanvas.value, {
    type: 'bar',

    data: {
      labels: ['Stok Girişi', 'Stok Çıkışı', 'Depo Transferi'],

      datasets: [{
        label: 'Ürün Miktarı',

        data: [
          totalIncoming.value,
          totalOutgoing.value,
          totalTransferred.value
        ],

        backgroundColor: [
          '#3ac47d',
          '#d92550',
          '#16aaff'
        ],

        borderRadius: 7,
        maxBarThickness: 55
      }]
    },

    options: {
      responsive: true,
      maintainAspectRatio: false,

      plugins: {
        legend: {
          display: false
        }
      },

      scales: {
        y: {
          beginAtZero: true,
          ticks: {
            precision: 0
          }
        },

        x: {
          grid: {
            display: false
          }
        }
      }
    }
  })
}

onMounted(async () => {
  await inventoryStore.fetchProducts()
  await inventoryStore.fetchWarehouses()
  await inventoryStore.fetchMovements()

  await nextTick()
  renderChart()
})
watch(
  movements,
  async () => {
    await nextTick()
    renderChart()
  },
  { deep: true }
)

onBeforeUnmount(() => {
  movementChart?.destroy()
})

// ==========================================
// MODAL
// ==========================================

function openAddModal() {
  form.value = emptyForm()
  formError.value = ''
  showModal.value = true
}

function closeModal() {
  showModal.value = false
  formError.value = ''
}

// ==========================================
// SAVE MOVEMENT
// ==========================================

async function saveMovement() {
  formError.value = ''

  const product = products.value.find(
    item => Number(item.id) === Number(form.value.productId)
  )

  const source = warehouses.value.find(
    item => Number(item.id) === Number(form.value.warehouseId)
  )

  const destination = warehouses.value.find(
    item => Number(item.id) === Number(form.value.destinationId)
  )

  const quantity = Number(form.value.quantity)

  if (!product || !source) {
    formError.value = 'Lütfen ürün ve depo seçin.'
    return
  }

  if (!Number.isInteger(quantity) || quantity <= 0) {
    formError.value = 'Miktar pozitif bir tam sayı olmalıdır.'
    return
  }

  if (form.value.type === 'transfer') {
    formError.value = 'Depolar arası transfer henüz API tarafında desteklenmiyor.'
    return
  }

  if (
    form.value.type === 'out' &&
    source.stock < quantity
  ) {
    formError.value = 'Kaynak depoda yeterli stok bulunmuyor.'
    return
  }

  if (
    form.value.type === 'out' &&
    product.stock < quantity
  ) {
    formError.value = 'Toplam ürün stoğu bu çıkış için yetersiz.'
    return
  }

  try {
    const response = await import('@/services/api').then(({ default: api }) =>
      api.post('/stock-movements/', {
        request_id: crypto.randomUUID(),
        warehouse_id: source.id,
        product_id: product.id,
        movement_type: form.value.type,
        quantity,
        description: form.value.note || ''
      })
    )

    await inventoryStore.fetchProducts()
    await inventoryStore.fetchWarehouses()
    await inventoryStore.fetchMovements()

    showToast('Stok hareketi başarıyla kaydedildi.')
    closeModal()
  } catch (error) {
    formError.value =
      error.response?.data?.detail ||
      'Stok hareketi kaydedilirken bir hata oluştu.'
  }
}

// ==========================================
// FILTERS
// ==========================================

function resetFilters() {
  searchQuery.value = ''
  selectedType.value = ''
  selectedWarehouse.value = ''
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
.movements-page {
  position: relative;
}

.movement-count {
  margin-left: 10px;
  color: #888;
  font-size: 12px;
  font-weight: normal;
}

/* CHART */

.movement-chart {
  position: relative;
  width: 100%;
  height: 310px;
}

/* SUMMARY */

.movement-type-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 14px 0;
  border-bottom: 1px solid #f1f3f5;
  font-size: 13px;
}

.movement-type-left {
  display: flex;
  align-items: center;
  gap: 10px;
}

.type-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
}

.movement-summary {
  background: #f8f9fa;
  border-radius: 7px;
  padding: 18px;
  margin-top: 20px;
}

.summary-title {
  font-size: 12px;
  color: #777;
}

.summary-value {
  font-size: 28px;
  font-weight: 700;
  margin: 5px 0;
}

/* TABLE */

.reference-badge {
  background: #f1f3f5;
  color: #495057;
  padding: 5px 8px;
  border-radius: 4px;
  font-size: 11px;
  font-weight: 600;
}

.product-name {
  font-weight: 600;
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

.empty-icon {
  font-size: 42px;
  color: #adb5bd;
  margin-bottom: 12px;
}

.badge-success {
  background: #d9f3e5;
  color: #18794e;
}

.badge-danger {
  background: #ffe0e0;
  color: #b42318;
}

.badge-info {
  background: #dceeff;
  color: #1766a6;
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

.movement-modal {
  background: #fff;
  width: 100%;
  max-width: 600px;
  border-radius: 8px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
  max-height: 90vh;
  overflow-y: auto;
}

.movement-modal-header {
  display: flex;
  justify-content: space-between;
  padding: 22px 25px;
  border-bottom: 1px solid #eee;
}

.movement-modal-header h5 {
  margin-bottom: 5px;
  font-weight: 700;
}

.movement-modal-header p {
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

.movement-modal-body {
  padding: 25px;
}

.movement-modal-body label {
  font-weight: 600;
  font-size: 13px;
}

.movement-modal-footer {
  padding: 18px 25px;
  border-top: 1px solid #eee;
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

/* STOCK INFO */

.stock-info-box {
  background: #f1f5ff;
  padding: 15px;
  border-radius: 7px;
  display: flex;
  justify-content: space-between;
  gap: 15px;
  margin-bottom: 18px;
}

.stock-info-box small {
  display: block;
  color: #777;
  margin-bottom: 5px;
}

.stock-info-box strong {
  color: #3f6ad8;
}

/* TOAST */

.movement-toast {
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
  .movement-chart {
    height: 250px;
  }

  .movement-modal-body {
    padding: 18px;
  }
}
</style>
