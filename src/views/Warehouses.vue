
<template>
  <div class="warehouses-page">
    <!-- PAGE HEADER -->
    <div class="app-page-title">
      <div class="page-title-wrapper">
        <div class="page-title-heading">
          <div>
            Depo Yönetimi
            <div class="page-title-subheading">
              Depolarınızı, stok miktarlarını ve depo bilgilerini yönetin.
            </div>
          </div>
        </div>

        <div class="page-title-actions">
          <button class="btn btn-primary" @click="openAddModal">
            <i class="pe-7s-plus btn-icon-wrapper"></i>
            Yeni Depo Ekle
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
              <div class="widget-heading">Toplam Depo</div>
              <div class="widget-subheading">Kayıtlı depo sayısı</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-primary">
                {{ warehouses.length }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card mb-3 widget-content">
          <div class="widget-content-wrapper">
            <div class="widget-content-left">
              <div class="widget-heading">Aktif Depo</div>
              <div class="widget-subheading">Kullanıma açık depolar</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-success">
                {{ activeWarehouses }}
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
              <div class="widget-subheading">Depolardaki ürün miktarı</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-info">
                {{ totalStock.toLocaleString('tr-TR') }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card mb-3 widget-content">
          <div class="widget-content-wrapper">
            <div class="widget-content-left">
              <div class="widget-heading">Ürün Çeşidi</div>
              <div class="widget-subheading">Depolardaki kayıtlı ürünler</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-warning">
                {{ totalProductTypes }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- CHARTS AND SUMMARY -->
    <div class="row">
      <div class="col-lg-7">
        <div class="main-card mb-3 card">
          <div class="card-header">
            Depolara Göre Stok Dağılımı
          </div>

          <div class="card-body">
            <div class="warehouse-chart">
              <canvas ref="stockCanvas"></canvas>
            </div>
          </div>
        </div>
      </div>

      <div class="col-lg-5">
        <div class="main-card mb-3 card">
          <div class="card-header">
            Depo Stok Durumu
          </div>

          <div class="card-body">
            <div
              v-for="warehouse in warehouses"
              :key="warehouse.id"
              class="capacity-item"
            >
              <div class="capacity-heading">
                <div>
                  <strong>{{ warehouse.name }}</strong>
                  <small>{{ warehouse.location }}</small>
                </div>

                <strong class="text-primary">
                  {{ Number(warehouse.stock || 0).toLocaleString('tr-TR') }} adet
                </strong>
              </div>

              <div class="progress">
                <div
                  class="progress-bar bg-primary"
                  :style="{ width: stockPercentage(warehouse) + '%' }"
                ></div>
              </div>

              <div class="capacity-footer">
                <span>{{ warehouse.productCount }} ürün çeşidi</span>
                <span>{{ warehouse.status === 'active' ? 'Aktif' : 'Pasif' }}</span>
              </div>
            </div>

            <div
              v-if="warehouses.length === 0"
              class="text-center text-muted py-4"
            >
              Henüz depo bulunmuyor.
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- WAREHOUSE TABLE -->
    <div class="main-card mb-3 card">
      <div class="card-header">
        <div class="card-header-title">
          Depo Listesi
          <span class="warehouse-count">
            {{ filteredWarehouses.length }} depo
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
                placeholder="Depo adı veya konum ara..."
              />
            </div>
          </div>

          <div class="col-md-3 mb-2">
            <select v-model="selectedStatus" class="form-control">
              <option value="">Tüm Durumlar</option>
              <option value="active">Aktif</option>
              <option value="inactive">Pasif</option>
            </select>
          </div>
        </div>

        <!-- TABLE -->
        <div class="table-responsive">
          <table class="table table-hover align-middle">
            <thead>
              <tr>
                <th>DEPO</th>
                <th>KONUM</th>
                <th>ÜRÜN ÇEŞİDİ</th>
                <th>STOK MİKTARI</th>
                <th>DURUM</th>
                <th>İŞLEMLER</th>
              </tr>
            </thead>

            <tbody>
              <tr
                v-for="warehouse in filteredWarehouses"
                :key="warehouse.id"
              >
                <td>
                  <div class="warehouse-name">
                    <i class="pe-7s-home warehouse-icon"></i>
                    {{ warehouse.name }}
                  </div>
                </td>

                <td>{{ warehouse.location }}</td>

                <td>{{ warehouse.productCount }}</td>

                <td>
                  <strong>
                    {{ Number(warehouse.stock || 0).toLocaleString('tr-TR') }}
                  </strong>
                  <small class="text-muted"> adet</small>
                </td>

                <td>
                  <span
                    class="badge"
                    :class="warehouse.status === 'active'
                      ? 'badge-success'
                      : 'badge-secondary'"
                  >
                    {{ warehouse.status === 'active' ? 'Aktif' : 'Pasif' }}
                  </span>
                </td>

                <td>
                  <button
                    class="btn btn-sm btn-outline-primary mr-1"
                    title="Düzenle"
                    @click="openEditModal(warehouse)"
                  >
                    <i class="pe-7s-pen"></i>
                  </button>

                  <button
                    class="btn btn-sm btn-outline-danger"
                    title="Sil"
                    @click="deleteWarehouse(warehouse)"
                  >
                    <i class="pe-7s-trash"></i>
                  </button>
                </td>
              </tr>

              <tr v-if="filteredWarehouses.length === 0">
                <td colspan="6" class="text-center py-5">
                  <i class="pe-7s-home empty-icon"></i>
                  <h5>Depo bulunamadı</h5>
                  <p class="text-muted">
                    Arama veya filtre kriterlerinizi değiştirebilirsiniz.
                  </p>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="table-footer">
          Gösterilen depo: {{ filteredWarehouses.length }}
        </div>
      </div>
    </div>

    <!-- ADD / EDIT MODAL -->
    <div
      v-if="showModal"
      class="modal-backdrop-custom"
      @click.self="closeModal"
    >
      <div class="warehouse-modal">
        <div class="warehouse-modal-header">
          <div>
            <h5>
              {{ editingWarehouse ? 'Depoyu Düzenle' : 'Yeni Depo Ekle' }}
            </h5>
            <p>Depo bilgilerini aşağıdan doldurun.</p>
          </div>

          <button class="modal-close" @click="closeModal">
            ×
          </button>
        </div>

        <form @submit.prevent="saveWarehouse">
          <div class="warehouse-modal-body">
            <div class="form-group">
              <label>Depo Adı *</label>
              <input
                v-model.trim="form.name"
                type="text"
                class="form-control"
                placeholder="Örn. İstanbul Merkez Depo"
                required
              />
            </div>

            <div class="form-group">
              <label>Konum</label>
              <input
                v-model.trim="form.location"
                type="text"
                class="form-control"
                placeholder="Örn. İstanbul"
              />
            </div>

            <div class="form-group">
              <label>Açıklama</label>
              <textarea
                v-model.trim="form.description"
                class="form-control"
                rows="3"
                placeholder="Depo hakkında açıklama..."
              ></textarea>
            </div>

            <div v-if="formError" class="alert alert-danger">
              {{ formError }}
            </div>
          </div>

          <div class="warehouse-modal-footer">
            <button
              type="button"
              class="btn btn-light"
              @click="closeModal"
            >
              İptal
            </button>

            <button
              type="submit"
              class="btn btn-primary"
              :disabled="saving"
            >
              {{ saving ? 'Kaydediliyor...' : (editingWarehouse ? 'Değişiklikleri Kaydet' : 'Depoyu Kaydet') }}
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- TOAST -->
    <div v-if="toastMessage" class="warehouse-toast">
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
import api from '../services/api'
import Chart from 'chart.js/auto'

const inventoryStore = useInventoryStore()

// ==========================================
// WAREHOUSE DATA
// ==========================================

const warehouses = computed(() => inventoryStore.warehouses)

// ==========================================
// FILTERS
// ==========================================

const searchQuery = ref('')
const selectedStatus = ref('')

// ==========================================
// MODAL
// ==========================================

const showModal = ref(false)
const editingWarehouse = ref(null)
const formError = ref('')
const toastMessage = ref('')
const saving = ref(false)

const emptyForm = () => ({
  name: '',
  location: '',
  description: ''
})

const form = ref(emptyForm())

// ==========================================
// CHART
// ==========================================

const stockCanvas = ref(null)
let stockChart = null

// ==========================================
// STATISTICS
// ==========================================

const activeWarehouses = computed(() =>
  warehouses.value.filter(
    warehouse => warehouse.status === 'active'
  ).length
)

const totalStock = computed(() =>
  warehouses.value.reduce(
    (total, warehouse) => total + Number(warehouse.stock || 0),
    0
  )
)

const totalProductTypes = computed(() =>
  warehouses.value.reduce(
    (total, warehouse) => total + Number(warehouse.productCount || 0),
    0
  )
)

// ==========================================
// FILTERED WAREHOUSES
// ==========================================

const filteredWarehouses = computed(() => {
  const query = searchQuery.value.toLocaleLowerCase('tr-TR')

  return warehouses.value.filter(warehouse => {
    const name = String(warehouse.name || '').toLocaleLowerCase('tr-TR')
    const location = String(warehouse.location || '').toLocaleLowerCase('tr-TR')

    const matchesSearch =
      name.includes(query) || location.includes(query)

    const matchesStatus =
      !selectedStatus.value ||
      warehouse.status === selectedStatus.value

    return matchesSearch && matchesStatus
  })
})

// ==========================================
// STOCK BAR
// ==========================================

function stockPercentage(warehouse) {
  const maxStock = Math.max(
    ...warehouses.value.map(item => Number(item.stock || 0)),
    1
  )

  return Math.round(
    (Number(warehouse.stock || 0) / maxStock) * 100
  )
}

// ==========================================
// CHART
// ==========================================

function renderStockChart() {
  if (!stockCanvas.value) return

  stockChart?.destroy()

  stockChart = new Chart(stockCanvas.value, {
    type: 'bar',
    data: {
      labels: warehouses.value.map(warehouse => warehouse.name),
      datasets: [{
        label: 'Stok Miktarı',
        data: warehouses.value.map(warehouse => Number(warehouse.stock || 0)),
        backgroundColor: '#3f6ad8',
        borderRadius: 6,
        maxBarThickness: 45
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

// ==========================================
// LOAD WAREHOUSES
// ==========================================

async function loadWarehouses() {
  await inventoryStore.fetchWarehouses()
  await nextTick()
  renderStockChart()
}

onMounted(loadWarehouses)

watch(
  warehouses,
  async () => {
    await nextTick()
    renderStockChart()
  },
  { deep: true }
)

onBeforeUnmount(() => {
  stockChart?.destroy()
})

// ==========================================
// MODAL OPERATIONS
// ==========================================

function openAddModal() {
  editingWarehouse.value = null
  form.value = emptyForm()
  formError.value = ''
  showModal.value = true
}

function openEditModal(warehouse) {
  editingWarehouse.value = warehouse

  form.value = {
    name: warehouse.name || '',
    location: warehouse.address || warehouse.location || '',
    description: warehouse.description || ''
  }

  formError.value = ''
  showModal.value = true
}

function closeModal() {
  showModal.value = false
  formError.value = ''
  editingWarehouse.value = null
}

// ==========================================
// SAVE WAREHOUSE
// ==========================================

async function saveWarehouse() {
  formError.value = ''

  if (!form.value.name.trim()) {
    formError.value = 'Depo adı zorunludur.'
    return
  }

  const warehouseData = {
    name: form.value.name.trim(),
    address: form.value.location.trim() || null,
    description: form.value.description.trim() || null
  }

  saving.value = true

  try {
    if (editingWarehouse.value) {
      await api.put(
        `/warehouses/${editingWarehouse.value.id}`,
        warehouseData
      )

      showToast('Depo başarıyla güncellendi.')
    } else {
      await api.post('/warehouses/', warehouseData)

      showToast('Yeni depo başarıyla oluşturuldu.')
    }

    await inventoryStore.fetchWarehouses()
    closeModal()
  } catch (error) {
    console.error('Depo kaydetme hatası:', error)

    formError.value =
      error.response?.data?.detail ||
      'Depo kaydedilemedi. Backend bağlantısını kontrol edin.'
  } finally {
    saving.value = false
  }
}

// ==========================================
// DELETE WAREHOUSE
// ==========================================

async function deleteWarehouse(warehouse) {
  const approved = window.confirm(
    `"${warehouse.name}" deposunu silmek istediğinize emin misiniz?`
  )

  if (!approved) return

  try {
    await api.delete(`/warehouses/${warehouse.id}`)

    await inventoryStore.fetchWarehouses()

    showToast('Depo başarıyla silindi.')
  } catch (error) {
    console.error('Depo silme hatası:', error)

    const detail = error.response?.data?.detail

    alert(
      typeof detail === 'string'
        ? detail
        : 'Depo silinemedi. Depoda stok bulunup bulunmadığını kontrol edin.'
    )
  }
}

// ==========================================
// FILTER OPERATIONS
// ==========================================

function resetFilters() {
  searchQuery.value = ''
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
.warehouses-page {
  position: relative;
}

.warehouse-count {
  margin-left: 10px;
  color: #888;
  font-size: 12px;
  font-weight: normal;
}

/* CHART */

.warehouse-chart {
  position: relative;
  width: 100%;
  height: 310px;
}

/* STOCK SUMMARY */

.capacity-item {
  margin-bottom: 25px;
}

.capacity-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 9px;
}

.capacity-heading strong {
  font-size: 13px;
}

.capacity-heading small {
  display: block;
  color: #999;
  font-size: 11px;
  margin-top: 3px;
}

.capacity-footer {
  display: flex;
  justify-content: space-between;
  margin-top: 8px;
  font-size: 11px;
  color: #999;
}

.capacity-item .progress {
  height: 7px;
  border-radius: 10px;
  background: #f1f3f5;
}

.capacity-item .progress-bar {
  border-radius: 10px;
}

/* TABLE */

.warehouse-name {
  font-weight: 600;
  color: #343a40;
}

.warehouse-icon {
  color: #3f6ad8;
  font-size: 19px;
  margin-right: 5px;
  vertical-align: middle;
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

.warehouse-modal {
  background: #fff;
  width: 100%;
  max-width: 600px;
  border-radius: 8px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
  max-height: 90vh;
  overflow-y: auto;
}

.warehouse-modal-header {
  display: flex;
  justify-content: space-between;
  padding: 22px 25px;
  border-bottom: 1px solid #eee;
}

.warehouse-modal-header h5 {
  margin-bottom: 5px;
  font-weight: 700;
}

.warehouse-modal-header p {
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

.warehouse-modal-body {
  padding: 25px;
}

.warehouse-modal-body label {
  font-weight: 600;
  font-size: 13px;
}

.warehouse-modal-footer {
  padding: 18px 25px;
  border-top: 1px solid #eee;
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

/* TOAST */

.warehouse-toast {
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
  .warehouse-chart {
    height: 250px;
  }

  .warehouse-modal-body {
    padding: 18px;
  }
}
</style>
