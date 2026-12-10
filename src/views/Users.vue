
<template>
  <div class="users-page">
    <!-- Header -->
    <div class="app-page-title">
      <div class="page-title-wrapper">
        <div class="page-title-heading">
          <div>
            Kullanıcı Yönetimi
            <div class="page-title-subheading">
              Sistem kullanıcılarını, rollerini ve erişim durumlarını yönet
            </div>
          </div>
        </div>

        <div class="page-title-actions">
          <button class="btn btn-primary" @click="openCreateModal">
            <i class="pe-7s-user me-1"></i>
            Yeni Kullanıcı Ekle
          </button>
        </div>
      </div>
    </div>

    <!-- Statistics -->
    <div class="row g-3 mb-4">
      <div class="col-md-6 col-xl-3">
        <div class="card stat-card">
          <div class="card-body d-flex justify-content-between align-items-center">
            <div>
              <div class="stat-label">Toplam Kullanıcı</div>
              <div class="stat-value">{{ users.length }}</div>
              <div class="stat-description">Kayıtlı hesaplar</div>
            </div>
            <div class="stat-icon bg-primary-subtle text-primary">
              <i class="pe-7s-users"></i>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card stat-card">
          <div class="card-body d-flex justify-content-between align-items-center">
            <div>
              <div class="stat-label">Aktif Kullanıcı</div>
              <div class="stat-value">{{ activeUsers }}</div>
              <div class="stat-description">Erişimi açık hesaplar</div>
            </div>
            <div class="stat-icon bg-success-subtle text-success">
              <i class="pe-7s-check"></i>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card stat-card">
          <div class="card-body d-flex justify-content-between align-items-center">
            <div>
              <div class="stat-label">Yöneticiler</div>
              <div class="stat-value">{{ adminUsers }}</div>
              <div class="stat-description">Yönetici rolündeki hesaplar</div>
            </div>
            <div class="stat-icon bg-warning-subtle text-warning">
              <i class="pe-7s-id"></i>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-6 col-xl-3">
        <div class="card stat-card">
          <div class="card-body d-flex justify-content-between align-items-center">
            <div>
              <div class="stat-label">Pasif Kullanıcı</div>
              <div class="stat-value">{{ inactiveUsers }}</div>
              <div class="stat-description">Devre dışı hesaplar</div>
            </div>
            <div class="stat-icon bg-danger-subtle text-danger">
              <i class="pe-7s-lock"></i>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Role Overview -->
    <div class="row g-3 mb-4">
      <div class="col-md-4" v-for="role in roleOverview" :key="role.value">
        <div class="card role-card">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center">
              <div>
                <div class="role-title">{{ role.label }}</div>
                <div class="role-count">{{ role.count }} Kullanıcı</div>
                <small class="text-muted">{{ role.description }}</small>
              </div>
              <div class="role-icon" :class="role.color">
                <i :class="role.icon"></i>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- User Table -->
    <div class="card">
      <div class="card-header">
        <div>
          <h5 class="card-title mb-0">Kullanıcı Listesi</h5>
          <small class="text-muted">Kayıtlı kullanıcı hesaplarını yönet</small>
        </div>

        <span class="badge bg-primary">
          {{ filteredUsers.length }} Kullanıcı
        </span>
      </div>

      <div class="card-body">
        <div class="row g-3 mb-4">
          <div class="col-md-5">
            <div class="input-group">
              <span class="input-group-text">
                <i class="pe-7s-search"></i>
              </span>

              <input
                v-model="searchQuery"
                class="form-control"
                placeholder="İsim veya e-posta ara..."
              />
            </div>
          </div>

          <div class="col-md-3">
            <select v-model="roleFilter" class="form-select">
              <option value="">Tüm Roller</option>
              <option value="admin">Yönetici</option>
              <option value="manager">Depo Yöneticisi</option>
              <option value="employee">Personel</option>
            </select>
          </div>

          <div class="col-md-3">
            <select v-model="statusFilter" class="form-select">
              <option value="">Tüm Durumlar</option>
              <option value="active">Aktif</option>
              <option value="inactive">Pasif</option>
            </select>
          </div>

          <div class="col-md-1">
            <button
              class="btn btn-light border w-100"
              @click="clearFilters"
              title="Filtreleri temizle"
            >
              <i class="pe-7s-refresh"></i>
            </button>
          </div>
        </div>

        <div v-if="loading" class="text-center py-5">
          <div class="spinner-border text-primary"></div>
          <p class="text-muted mt-2">Kullanıcılar yükleniyor...</p>
        </div>

        <div v-else class="table-responsive">
          <table class="table table-hover align-middle">
            <thead>
              <tr>
                <th>Kullanıcı</th>
                <th>E-posta</th>
                <th>Telefon</th>
                <th>Rol</th>
                <th>Son Giriş</th>
                <th>Durum</th>
                <th class="text-end">İşlemler</th>
              </tr>
            </thead>

            <tbody>
              <tr v-for="user in filteredUsers" :key="user.id">
                <td>
                  <div class="d-flex align-items-center gap-2">
                    <div class="user-avatar" :class="avatarClass(user.role)">
                      {{ initials(user.name) }}
                    </div>

                    <div>
                      <div class="fw-semibold">{{ user.name }}</div>
                      <small class="text-muted">#{{ user.id }}</small>
                    </div>
                  </div>
                </td>

                <td>{{ user.email }}</td>
                <td>{{ user.phone || '-' }}</td>

                <td>
                  <span class="badge" :class="roleClass(user.role)">
                    {{ roleLabel(user.role) }}
                  </span>
                </td>

                <td>{{ user.lastLogin || 'Henüz giriş yapmadı' }}</td>

                <td>
                  <span
                    class="badge"
                    :class="user.status === 'active'
                      ? 'bg-success-subtle text-success'
                      : 'bg-danger-subtle text-danger'"
                  >
                    {{ user.status === 'active' ? 'Aktif' : 'Pasif' }}
                  </span>
                </td>

                <td class="text-end text-nowrap">
                  <button
                    class="btn btn-sm btn-light border me-1"
                    title="Düzenle"
                    @click="openEditModal(user)"
                  >
                    <i class="pe-7s-pen"></i>
                  </button>

                  <button
                    class="btn btn-sm btn-light border me-1"
                    title="Durumu değiştir"
                    @click="toggleStatus(user)"
                  >
                    <i
                      :class="user.status === 'active'
                        ? 'pe-7s-lock'
                        : 'pe-7s-unlock'"
                    ></i>
                  </button>

                  <button
                    class="btn btn-sm btn-light border text-danger"
                    title="Sil"
                    @click="deleteUser(user)"
                  >
                    <i class="pe-7s-trash"></i>
                  </button>
                </td>
              </tr>

              <tr v-if="filteredUsers.length === 0">
                <td colspan="7" class="text-center text-muted py-5">
                  Kullanıcı bulunamadı.
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <!-- Create/Edit Modal -->
    <div
      v-if="showModal"
      class="custom-modal-backdrop"
      @click.self="closeModal"
    >
      <div class="custom-modal">
        <div class="modal-heading">
          <div>
            <h5 class="mb-1">
              {{ editingUser ? 'Kullanıcıyı Düzenle' : 'Yeni Kullanıcı Ekle' }}
            </h5>

            <small class="text-muted">
              Kullanıcı bilgilerini ve erişim rolünü belirle
            </small>
          </div>

          <button class="btn-close" @click="closeModal"></button>
        </div>

        <form @submit.prevent="saveUser">
          <div class="modal-content-area">
            <div class="row g-3">
              <div class="col-md-6">
                <label class="form-label">Ad Soyad *</label>
                <input
                  v-model.trim="form.name"
                  class="form-control"
                  placeholder="Ad Soyad"
                  required
                />
              </div>

              <div class="col-md-6">
                <label class="form-label">E-posta *</label>
                <input
                  v-model.trim="form.email"
                  type="email"
                  class="form-control"
                  placeholder="ornek@mail.com"
                  required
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

              <!-- Password: only required for new users -->
              <div v-if="!editingUser" class="col-md-6">
                <label class="form-label">Şifre *</label>
                <input
                  v-model="form.password"
                  type="password"
                  class="form-control"
                  placeholder="En az 8 karakter"
                  minlength="8"
                  required
                />
                <small class="text-muted">
                  Şifre veritabanında güvenli şekilde özetlenerek saklanır.
                </small>
              </div>

              <div class="col-md-6">
                <label class="form-label">Kullanıcı Rolü *</label>
                <select v-model="form.role" class="form-select">
                  <option value="admin">Yönetici</option>
                  <option value="manager">Depo Yöneticisi</option>
                  <option value="employee">Personel</option>
                </select>
              </div>

              <div class="col-md-6">
                <label class="form-label">Hesap Durumu</label>
                <select v-model="form.status" class="form-select">
                  <option value="active">Aktif</option>
                  <option value="inactive">Pasif</option>
                </select>
              </div>
            </div>

            <div class="permission-info mt-4">
              <div class="d-flex align-items-center gap-2 mb-2">
                <i class="pe-7s-shield"></i>
                <strong>Rol Yetkileri</strong>
              </div>

              <p class="mb-0">{{ roleDescription(form.role) }}</p>

              <small class="text-muted d-block mt-2">
                Gerçek erişim kontrolleri backend tarafında ayrıca uygulanmalıdır.
              </small>
            </div>
          </div>

          <div class="modal-footer-area">
            <button
              type="button"
              class="btn btn-light border"
              @click="closeModal"
              :disabled="saving"
            >
              Vazgeç
            </button>

            <button
              type="submit"
              class="btn btn-primary"
              :disabled="saving"
            >
              <span
                v-if="saving"
                class="spinner-border spinner-border-sm me-1"
              ></span>

              {{
                saving
                  ? 'Kaydediliyor...'
                  : editingUser
                    ? 'Değişiklikleri Kaydet'
                    : 'Kullanıcı Oluştur'
              }}
            </button>
          </div>
        </form>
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
import { ref, computed, onMounted, onBeforeUnmount } from 'vue'
import { useUsersStore } from '../stores'

// ==========================================
// USERS STORE
// ==========================================

const usersStore = useUsersStore()

const users = computed(() => usersStore.users)
const loading = computed(() => usersStore.loading)

// ==========================================
// FILTERS
// ==========================================

const searchQuery = ref('')
const roleFilter = ref('')
const statusFilter = ref('')

// ==========================================
// MODAL
// ==========================================

const showModal = ref(false)
const editingUser = ref(null)
const saving = ref(false)

const toastMessage = ref('')
let toastTimer = null

const emptyForm = () => ({
  name: '',
  email: '',
  phone: '',
  password: '',
  role: 'employee',
  status: 'active'
})

const form = ref(emptyForm())

// ==========================================
// STATISTICS
// ==========================================

const activeUsers = computed(() =>
  users.value.filter(user => user.status === 'active').length
)

const inactiveUsers = computed(() =>
  users.value.filter(user => user.status === 'inactive').length
)

const adminUsers = computed(() =>
  users.value.filter(user => user.role === 'admin').length
)

const roleOverview = computed(() => [
  {
    value: 'admin',
    label: 'Yöneticiler',
    count: users.value.filter(user => user.role === 'admin').length,
    description: 'Tam yönetim yetkisi',
    icon: 'pe-7s-id',
    color: 'role-purple'
  },
  {
    value: 'manager',
    label: 'Depo Yöneticileri',
    count: users.value.filter(user => user.role === 'manager').length,
    description: 'Depo ve stok yönetimi',
    icon: 'pe-7s-display1',
    color: 'role-blue'
  },
  {
    value: 'employee',
    label: 'Personel',
    count: users.value.filter(user => user.role === 'employee').length,
    description: 'Sınırlı operasyon yetkisi',
    icon: 'pe-7s-user',
    color: 'role-green'
  }
])

// ==========================================
// FILTERED USERS
// ==========================================

const filteredUsers = computed(() => {
  let result = [...users.value]

  if (searchQuery.value.trim()) {
    const query = searchQuery.value.toLocaleLowerCase('tr')

    result = result.filter(user =>
      (user.name || '').toLocaleLowerCase('tr').includes(query) ||
      (user.email || '').toLocaleLowerCase('tr').includes(query)
    )
  }

  if (roleFilter.value) {
    result = result.filter(user => user.role === roleFilter.value)
  }

  if (statusFilter.value) {
    result = result.filter(user => user.status === statusFilter.value)
  }

  return result
})

// ==========================================
// ROLE HELPERS
// ==========================================

function roleLabel(role) {
  const labels = {
    admin: 'Yönetici',
    manager: 'Depo Yöneticisi',
    employee: 'Personel'
  }

  return labels[role] || role
}

function roleClass(role) {
  const classes = {
    admin: 'bg-purple-subtle text-purple',
    manager: 'bg-primary-subtle text-primary',
    employee: 'bg-info-subtle text-info'
  }

  return classes[role] || 'bg-secondary'
}

function avatarClass(role) {
  return {
    admin: 'avatar-admin',
    manager: 'avatar-manager',
    employee: 'avatar-employee'
  }[role] || ''
}

function initials(name) {
  return (name || '')
    .split(' ')
    .filter(Boolean)
    .slice(0, 2)
    .map(part => part[0].toLocaleUpperCase('tr'))
    .join('')
}

function roleDescription(role) {
  const descriptions = {
    admin: 'Kullanıcı yönetimi, ürünler, depolar, siparişler, raporlar ve sistem ayarlarına tam erişim.',
    manager: 'Depo yönetimi, stok hareketleri ve sipariş işlemlerini yönetebilir. Kullanıcı ve sistem ayarlarını değiştiremez.',
    employee: 'Kendisine tanımlanan operasyonel işlemleri görüntüleyebilir ve gerçekleştirebilir. Yönetim ayarlarına erişemez.'
  }

  return descriptions[role] || ''
}

// ==========================================
// NOTIFICATIONS
// ==========================================

function showToast(message) {
  toastMessage.value = message

  if (toastTimer) {
    clearTimeout(toastTimer)
  }

  toastTimer = setTimeout(() => {
    toastMessage.value = ''
  }, 3000)
}

// ==========================================
// FILTER ACTIONS
// ==========================================

function clearFilters() {
  searchQuery.value = ''
  roleFilter.value = ''
  statusFilter.value = ''
}

// ==========================================
// MODAL ACTIONS
// ==========================================

function openCreateModal() {
  editingUser.value = null
  form.value = emptyForm()
  showModal.value = true
}

function openEditModal(user) {
  editingUser.value = user

  form.value = {
    name: user.name || '',
    email: user.email || '',
    phone: user.phone || '',
    password: '',
    role: user.role || 'employee',
    status: user.status || 'active'
  }

  showModal.value = true
}

function closeModal() {
  if (saving.value) return

  showModal.value = false
  editingUser.value = null
  form.value = emptyForm()
}

// ==========================================
// SAVE USER - DATABASE
// ==========================================

async function saveUser() {
  if (saving.value) return

  if (!form.value.name.trim() || !form.value.email.trim()) {
    showToast('Ad soyad ve e-posta zorunludur.')
    return
  }

  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

  if (!emailPattern.test(form.value.email)) {
    showToast('Geçerli bir e-posta adresi gir.')
    return
  }

  if (!editingUser.value) {
    if (!form.value.password || form.value.password.length < 8) {
      showToast('Şifre en az 8 karakter olmalıdır.')
      return
    }
  }

  saving.value = true

  try {
    if (editingUser.value) {
      await usersStore.updateUser(editingUser.value.id, {
        name: form.value.name.trim(),
        email: form.value.email.trim(),
        phone: form.value.phone.trim() || null,
        role: form.value.role,
        status: form.value.status
      })

      showToast('Kullanıcı bilgileri güncellendi.')
    } else {
      await usersStore.addUser({
        name: form.value.name.trim(),
        email: form.value.email.trim(),
        phone: form.value.phone.trim() || null,
        password: form.value.password,
        role: form.value.role,
        status: form.value.status
      })

      showToast('Yeni kullanıcı veritabanına kaydedildi.')
    }

    showModal.value = false
    editingUser.value = null
    form.value = emptyForm()
  } catch (error) {
    console.error('Kullanıcı kaydedilemedi:', error)

    const message =
      error.response?.data?.detail ||
      'Kullanıcı kaydedilemedi. Backend bağlantısını kontrol et.'

    showToast(
      typeof message === 'string'
        ? message
        : 'Kullanıcı bilgileri geçersiz.'
    )
  } finally {
    saving.value = false
  }
}

// ==========================================
// USER STATUS - DATABASE
// ==========================================

async function toggleStatus(user) {
  const newStatus = user.status === 'active'
    ? 'inactive'
    : 'active'

  try {
    await usersStore.updateUser(user.id, {
      status: newStatus
    })

    showToast(
      newStatus === 'active'
        ? 'Kullanıcı hesabı aktifleştirildi.'
        : 'Kullanıcı hesabı pasifleştirildi.'
    )
  } catch (error) {
    console.error('Kullanıcı durumu değiştirilemedi:', error)

    showToast(
      error.response?.data?.detail ||
      'Kullanıcı durumu değiştirilemedi.'
    )
  }
}

// ==========================================
// DELETE USER - DATABASE
// ==========================================

async function deleteUser(user) {
  if (user.id === 1) {
    showToast('Ana yönetici hesabı silinemez.')
    return
  }

  const confirmed = window.confirm(
    `${user.name} kullanıcısını silmek istediğine emin misin?`
  )

  if (!confirmed) return

  try {
    await usersStore.deleteUser(user.id)
    showToast('Kullanıcı veritabanından silindi.')
  } catch (error) {
    console.error('Kullanıcı silinemedi:', error)

    showToast(
      error.response?.data?.detail ||
      'Kullanıcı silinemedi.'
    )
  }
}

// ==========================================
// LIFECYCLE
// ==========================================

onMounted(async () => {
  try {
    await usersStore.fetchUsers()
  } catch (error) {
    console.error('Kullanıcılar yüklenemedi:', error)
    showToast('Kullanıcılar veritabanından yüklenemedi.')
  }
})

onBeforeUnmount(() => {
  if (toastTimer) {
    clearTimeout(toastTimer)
  }
})
</script>

<style scoped>
.users-page {
  padding-bottom: 25px;
}

.card {
  border: 1px solid #edf0f4;
  border-radius: 10px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.025);
}

.stat-card {
  height: 100%;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.stat-card:hover,
.role-card:hover {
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

.stat-icon,
.role-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 25px;
  flex-shrink: 0;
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

.role-card {
  height: 100%;
  transition: 0.2s ease;
}

.role-title {
  font-size: 14px;
  font-weight: 700;
  color: #343a40;
  margin-bottom: 6px;
}

.role-count {
  font-size: 20px;
  font-weight: 700;
  color: #4e73df;
  margin-bottom: 4px;
}

.role-icon {
  font-size: 23px;
}

.role-purple {
  color: #805ad5;
  background: #f0eaff;
}

.role-blue {
  color: #4e73df;
  background: #edf2ff;
}

.role-green {
  color: #1cc88a;
  background: #e5f8ef;
}

.bg-purple-subtle {
  background: #f0eaff;
}

.text-purple {
  color: #805ad5;
}

.user-avatar {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  font-weight: 700;
  flex-shrink: 0;
}

.avatar-admin {
  color: #805ad5;
  background: #f0eaff;
}

.avatar-manager {
  color: #4e73df;
  background: #edf2ff;
}

.avatar-employee {
  color: #13855c;
  background: #e5f8ef;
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

.form-control,
.form-select {
  font-size: 13px;
  border-color: #e1e5eb;
}

.form-label {
  font-size: 12px;
  font-weight: 600;
  color: #5c6572;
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
}

.custom-modal {
  width: 100%;
  max-width: 650px;
  max-height: 92vh;
  background: #fff;
  border-radius: 12px;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  box-shadow: 0 15px 50px rgba(0, 0, 0, 0.18);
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
  padding: 24px;
  overflow-y: auto;
}

.modal-footer-area {
  padding: 16px 24px;
  border-top: 1px solid #edf0f4;
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

.permission-info {
  padding: 16px;
  background: #f5f8ff;
  border: 1px solid #e0e9ff;
  border-radius: 8px;
  font-size: 13px;
  color: #52627c;
}

.permission-info i {
  font-size: 22px;
  color: #4e73df;
}

.permission-info strong {
  color: #343a40;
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

  .custom-modal-backdrop {
    padding: 10px;
  }

  .modal-content-area {
    padding: 18px;
  }
}
</style>
