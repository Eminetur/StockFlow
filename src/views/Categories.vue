
<template>
  <div class="categories-page">

    <!-- PAGE HEADER -->
    <div class="app-page-title">
      <div class="page-title-wrapper">
        <div class="page-title-heading">
          <div>
            Kategori Yönetimi
            <div class="page-title-subheading">
              Ürün kategorilerinizi oluşturun ve yönetin.
            </div>
          </div>
        </div>

        <div class="page-title-actions">
          <button class="btn btn-primary" @click="openAddModal">
            <i class="pe-7s-plus btn-icon-wrapper"></i>
            Yeni Kategori Ekle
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
              <div class="widget-heading">Toplam Kategori</div>
              <div class="widget-subheading">Kayıtlı kategori sayısı</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-primary">
                {{ categories.length }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card mb-3 widget-content">
          <div class="widget-content-wrapper">
            <div class="widget-content-left">
              <div class="widget-heading">Toplam Ürün</div>
              <div class="widget-subheading">Kategorilere bağlı ürünler</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-success">
                {{ totalProducts }}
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
              <div class="widget-subheading">Tüm kategoriler</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-info">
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
              <div class="widget-heading">Stok Değeri</div>
              <div class="widget-subheading">Toplam ürün değeri</div>
            </div>
            <div class="widget-content-right">
              <div class="widget-numbers text-warning value-number">
                {{ formatCurrency(totalValue) }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- CHART + SUMMARY -->
    <div class="row">

      <div class="col-lg-7">
        <div class="main-card mb-3 card">
          <div class="card-header">
            Kategoriye Göre Ürün Dağılımı
          </div>

          <div class="card-body">
            <div class="category-chart">
              <canvas ref="categoryCanvas"></canvas>
            </div>
          </div>
        </div>
      </div>

      <div class="col-lg-5">
        <div class="main-card mb-3 card">
          <div class="card-header">
            Kategori Özeti
          </div>

          <div class="card-body">
            <div
              v-for="(category, index) in categorySummary"
              :key="category.id"
              class="summary-item"
            >
              <div class="summary-top">
                <div class="summary-name">
                  <span
                    class="category-dot"
                    :style="{ backgroundColor: chartColors[index % chartColors.length] }"
                  ></span>
                  {{ category.name }}
                </div>

                <strong>{{ category.productCount }} ürün</strong>
              </div>

              <div class="progress">
                <div
                  class="progress-bar"
                  :style="{
                    width: categoryPercentage(category.productCount) + '%',
                    backgroundColor: chartColors[index % chartColors.length]
                  }"
                ></div>
              </div>

              <div class="summary-bottom">
                <span>{{ category.stock }} adet stok</span>
                <span>{{ formatCurrency(category.value) }}</span>
              </div>
            </div>

            <div
              v-if="categorySummary.length === 0"
              class="text-center text-muted py-4"
            >
              Henüz kategori bulunmuyor.
            </div>
          </div>
        </div>
      </div>

    </div>

    <!-- CATEGORY TABLE -->
    <div class="main-card mb-3 card">

      <div class="card-header">
        <div class="card-header-title">
          Kategori Listesi
          <span class="category-count">
            {{ filteredCategories.length }} kategori
          </span>
        </div>

        <div class="btn-actions-pane-right">
          <button
            class="btn btn-outline-primary btn-sm"
            @click="resetSearch"
          >
            Temizle
          </button>
        </div>
      </div>

      <div class="card-body">

        <!-- SEARCH -->
        <div class="row mb-4">
          <div class="col-md-5">
            <div class="search-wrapper">
              <i class="pe-7s-search"></i>
              <input
                v-model="searchQuery"
                type="text"
                class="form-control"
                placeholder="Kategori adı veya açıklama ara..."
              />
            </div>
          </div>
        </div>

        <!-- TABLE -->
        <div class="table-responsive">
          <table class="table table-hover align-middle">
            <thead>
              <tr>
                <th>KATEGORİ</th>
                <th>AÇIKLAMA</th>
                <th>ÜRÜN SAYISI</th>
                <th>TOPLAM STOK</th>
                <th>STOK DEĞERİ</th>
                <th>İŞLEMLER</th>
              </tr>
            </thead>

            <tbody>
              <tr
                v-for="category in filteredCategories"
                :key="category.id"
              >
                <td>
                  <div class="category-name">
                    {{ category.name }}
                  </div>
                  <small class="text-muted">
                    CAT-{{ String(category.id).padStart(3, '0') }}
                  </small>
                </td>

                <td>{{ category.description || '-' }}</td>

                <td>
                  <span class="count-badge">
                    {{ getCategoryProducts(category.name).length }}
                  </span>
                </td>

                <td>
                  <strong>
                    {{ getCategoryStock(category.name) }}
                  </strong>
                </td>

                <td class="font-weight-bold">
                  {{ formatCurrency(getCategoryValue(category.name)) }}
                </td>

                <td>
                  <button
                    class="btn btn-sm btn-outline-primary mr-1"
                    title="Düzenle"
                    @click="openEditModal(category)"
                  >
                    <i class="pe-7s-pen"></i>
                  </button>

                  <button
                    class="btn btn-sm btn-outline-danger"
                    title="Sil"
                    @click="deleteCategory(category)"
                  >
                    <i class="pe-7s-trash"></i>
                  </button>
                </td>
              </tr>

              <tr v-if="filteredCategories.length === 0">
                <td colspan="6" class="text-center py-5">
                  <i class="pe-7s-folder empty-icon"></i>
                  <h5>Kategori bulunamadı</h5>
                  <p class="text-muted">
                    Arama kriterlerinizi değiştirebilirsiniz.
                  </p>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="table-footer">
          Gösterilen kategori: {{ filteredCategories.length }}
        </div>
      </div>
    </div>

    <!-- MODAL -->
    <div
      v-if="showModal"
      class="modal-backdrop-custom"
      @click.self="closeModal"
    >
      <div class="category-modal">

        <div class="category-modal-header">
          <div>
            <h5>
              {{ editingCategory ? 'Kategoriyi Düzenle' : 'Yeni Kategori Ekle' }}
            </h5>
            <p>Kategori bilgilerini doldurun.</p>
          </div>

          <button class="modal-close" @click="closeModal">
            ×
          </button>
        </div>

        <form @submit.prevent="saveCategory">
          <div class="category-modal-body">

            <div class="form-group">
              <label>Kategori Adı *</label>
              <input
                v-model.trim="form.name"
                type="text"
                class="form-control"
                placeholder="Örn. Elektronik"
                required
              />
            </div>

            <div class="form-group">
              <label>Açıklama</label>
              <textarea
                v-model.trim="form.description"
                class="form-control"
                rows="3"
                placeholder="Kategori hakkında açıklama..."
              ></textarea>
            </div>

            <div v-if="formError" class="alert alert-danger">
              {{ formError }}
            </div>

          </div>

          <div class="category-modal-footer">
            <button
              type="button"
              class="btn btn-light"
              @click="closeModal"
            >
              İptal
            </button>

            <button type="submit" class="btn btn-primary">
              {{ editingCategory ? 'Değişiklikleri Kaydet' : 'Kategori Oluştur' }}
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- TOAST -->
    <div v-if="toastMessage" class="category-toast">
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

import api from '@/services/api'
import { useInventoryStore } from '../stores'
import Chart from 'chart.js/auto'

const inventoryStore = useInventoryStore()

// ==========================================
// CATEGORY DATA
// ==========================================

const categories = computed({
  get: () => inventoryStore.categories,
  set: value => {
    inventoryStore.categories = value
  }
})

// ==========================================
// PRODUCT DATA
// ==========================================

const products = computed({
  get: () => inventoryStore.products,
  set: value => {
    inventoryStore.products = value
  }
})

// ==========================================
// SEARCH
// ==========================================

const searchQuery = ref('')

// ==========================================
// MODAL
// ==========================================

const showModal = ref(false)
const editingCategory = ref(null)
const formError = ref('')
const toastMessage = ref('')

const emptyForm = () => ({
  name: '',
  description: ''
})

const form = ref(emptyForm())

// ==========================================
// CHART
// ==========================================

const categoryCanvas = ref(null)
let categoryChart = null

const chartColors = [
  '#3f6ad8',
  '#16aaff',
  '#f7b924',
  '#3ac47d',
  '#d92550',
  '#794c8a'
]

// ==========================================
// STATISTICS
// ==========================================

const totalProducts = computed(() => products.value.length)

const totalStock = computed(() =>
  products.value.reduce(
    (total, product) => total + Number(product.stock),
    0
  )
)

const totalValue = computed(() =>
  products.value.reduce(
    (total, product) =>
      total + Number(product.price) * Number(product.stock),
    0
  )
)

// ==========================================
// CATEGORY DATA HELPERS
// ==========================================
function getCategoryProducts(categoryName) {
  const category = categories.value.find(
    item => item.name === categoryName
  )

  if (!category) return []

  return products.value.filter(
    product => Number(product.category_id) === Number(category.id)
  )
}
function getCategoryStock(categoryName) {
  return getCategoryProducts(categoryName).reduce(
    (total, product) => total + Number(product.stock),
    0
  )
}

function getCategoryValue(categoryName) {
  return getCategoryProducts(categoryName).reduce(
    (total, product) =>
      total + Number(product.price) * Number(product.stock),
    0
  )
}

// ==========================================
// CATEGORY SUMMARY
// ==========================================

const categorySummary = computed(() =>
  categories.value.map(category => ({
    ...category,
    productCount: getCategoryProducts(category.name).length,
    stock: getCategoryStock(category.name),
    value: getCategoryValue(category.name)
  }))
)

// ==========================================
// FILTERED CATEGORIES
// ==========================================

const filteredCategories = computed(() => {
  const query = searchQuery.value.toLocaleLowerCase('tr-TR')

  return categorySummary.value.filter(category =>
    category.name.toLocaleLowerCase('tr-TR').includes(query) ||
    category.description.toLocaleLowerCase('tr-TR').includes(query)
  )
})

function categoryPercentage(count) {
  if (totalProducts.value === 0) return 0

  return (count / totalProducts.value) * 100
}

// ==========================================
// FORMAT
// ==========================================

function formatCurrency(value) {
  return new Intl.NumberFormat('tr-TR', {
    style: 'currency',
    currency: 'TRY',
    maximumFractionDigits: 2
  }).format(value)
}

// ==========================================
// CHART RENDER
// ==========================================

function renderCategoryChart() {
  if (!categoryCanvas.value) return

  if (categoryChart) {
    categoryChart.destroy()
  }

  categoryChart = new Chart(categoryCanvas.value, {
    type: 'doughnut',

    data: {
      labels: categories.value.map(category => category.name),

      datasets: [{
        data: categories.value.map(category =>
          getCategoryProducts(category.name).length
        ),

        backgroundColor: categories.value.map(
          (_, index) => chartColors[index % chartColors.length]
        ),

        borderWidth: 0,
        hoverOffset: 8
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
            padding: 20
          }
        }
      }
    }
  })
}

onMounted(async () => {
  await Promise.all([
    inventoryStore.fetchCategories(),
    inventoryStore.fetchProducts()
  ])

  await nextTick()
  renderCategoryChart()
})

watch(
  [categories, products],
  async () => {
    await nextTick()
    renderCategoryChart()
  },
  { deep: true }
)

onBeforeUnmount(() => {
  categoryChart?.destroy()
})

// ==========================================
// MODAL OPERATIONS
// ==========================================

function openAddModal() {
  editingCategory.value = null
  form.value = emptyForm()
  formError.value = ''
  showModal.value = true
}

function openEditModal(category) {
  editingCategory.value = category

  form.value = {
    name: category.name,
    description: category.description
  }

  formError.value = ''
  showModal.value = true
}

function closeModal() {
  showModal.value = false
  formError.value = ''
}

// ==========================================
// SAVE CATEGORY
// ==========================================


async function saveCategory() {
  formError.value = ''

  if (!form.value.name.trim()) {
    formError.value = 'Kategori adı zorunludur.'
    return
  }

  const duplicate = categories.value.some(category =>
    category.name.toLocaleLowerCase('tr-TR') ===
      form.value.name.trim().toLocaleLowerCase('tr-TR') &&
    category.id !== editingCategory.value?.id
  )

  if (duplicate) {
    formError.value = 'Bu kategori zaten mevcut.'
    return
  }

  try {
    const categoryData = {
      name: form.value.name.trim(),
      description: form.value.description || ''
    }

    if (editingCategory.value) {
      await api.put(
        `/categories/${editingCategory.value.id}`,
        categoryData
      )

      showToast('Kategori başarıyla güncellendi.')
    } else {
      await api.post('/categories/', categoryData)

      showToast('Yeni kategori oluşturuldu.')
    }

    await inventoryStore.fetchCategories()
    closeModal()
  } catch (error) {
    console.error('Kategori kaydedilemedi:', error)

    formError.value =
      error.response?.data?.detail || 'Kategori kaydedilemedi.'
  }
}

// ==========================================
// DELETE CATEGORY
// ==========================================


async function deleteCategory(category) {
  const relatedProducts = getCategoryProducts(category.name)

  if (relatedProducts.length > 0) {
    alert(
      `Bu kategoriye bağlı ${relatedProducts.length} ürün bulunuyor. Önce bu ürünleri başka bir kategoriye taşımalısınız.`
    )
    return
  }

  const approved = window.confirm(
    `"${category.name}" kategorisini silmek istediğinize emin misiniz?`
  )

  if (!approved) return

  try {
    await api.delete(`/categories/${category.id}`)

    await inventoryStore.fetchCategories()

    showToast('Kategori silindi.')
  } catch (error) {
    console.error('Kategori silinemedi:', error)

    alert(
      error.response?.data?.detail || 'Kategori silinemedi.'
    )
  }
}

// ==========================================
// SEARCH
// ==========================================

function resetSearch() {
  searchQuery.value = ''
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
.categories-page {
  position: relative;
}

.value-number {
  font-size: 20px !important;
}

.category-count {
  margin-left: 10px;
  color: #888;
  font-size: 12px;
  font-weight: normal;
}

/* CHART */

.category-chart {
  height: 310px;
  position: relative;
}

/* SUMMARY */

.summary-item {
  margin-bottom: 23px;
}

.summary-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 9px;
  font-size: 13px;
}

.summary-name {
  font-weight: 600;
}

.category-dot {
  display: inline-block;
  width: 9px;
  height: 9px;
  border-radius: 50%;
  margin-right: 7px;
}

.summary-bottom {
  display: flex;
  justify-content: space-between;
  margin-top: 7px;
  font-size: 11px;
  color: #999;
}

.progress {
  height: 7px;
  border-radius: 10px;
  background: #f1f3f5;
}

.progress-bar {
  border-radius: 10px;
}

/* TABLE */

.category-name {
  font-weight: 600;
  color: #343a40;
}

.count-badge {
  background: #e8efff;
  color: #3f6ad8;
  padding: 5px 10px;
  border-radius: 5px;
  font-size: 12px;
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

.category-modal {
  background: #fff;
  width: 100%;
  max-width: 550px;
  border-radius: 8px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
}

.category-modal-header {
  display: flex;
  justify-content: space-between;
  padding: 22px 25px;
  border-bottom: 1px solid #eee;
}

.category-modal-header h5 {
  margin-bottom: 5px;
  font-weight: 700;
}

.category-modal-header p {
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

.category-modal-body {
  padding: 25px;
}

.category-modal-body label {
  font-weight: 600;
  font-size: 13px;
}

.category-modal-footer {
  padding: 18px 25px;
  border-top: 1px solid #eee;
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

/* TOAST */

.category-toast {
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
  .category-chart {
    height: 250px;
  }
}
</style>
