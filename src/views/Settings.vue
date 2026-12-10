
<template>
  <div class="app-page-title">
    <div class="page-title-wrapper">
      <div class="page-title-heading">
        <div>
          Ayarlar
          <div class="page-title-subheading">
            StockFlow çalışma alanınızı yönetin
          </div>
        </div>
      </div>

      <div class="page-title-actions" v-if="activeTab !== 'security'">
        <button class="btn btn-primary" @click="saveSettings" :disabled="saving">
          <i class="pe-7s-diskette me-2"></i>
          {{ saving ? 'Kaydediliyor...' : 'Değişiklikleri Kaydet' }}
        </button>
      </div>
    </div>
  </div>

  <div class="row">
    <div class="col-lg-3">
      <div class="main-card mb-3 card">
        <div class="card-body p-2">
          <div class="settings-menu-title">GENEL</div>

          <button
            v-for="item in menu"
            :key="item.id"
            class="settings-menu-item"
            :class="{ active: activeTab === item.id }"
            @click="activeTab = item.id"
          >
            <i :class="item.icon"></i>
            <span>{{ item.title }}</span>
            <i class="pe-7s-angle-right ms-auto arrow"></i>
          </button>

          <div class="settings-menu-title mt-4">HESAP</div>

          <button
            class="settings-menu-item"
            :class="{ active: activeTab === 'profile' }"
            @click="activeTab = 'profile'"
          >
            <i class="pe-7s-user"></i>
            <span>Profil Bilgileri</span>
            <i class="pe-7s-angle-right ms-auto arrow"></i>
          </button>

          <button
            class="settings-menu-item"
            :class="{ active: activeTab === 'security' }"
            @click="activeTab = 'security'"
          >
            <i class="pe-7s-lock"></i>
            <span>Güvenlik</span>
            <i class="pe-7s-angle-right ms-auto arrow"></i>
          </button>
        </div>
      </div>

      <div class="main-card card">
        <div class="card-body">
          <div class="d-flex align-items-center">
            <div class="settings-help-icon">
              <i class="pe-7s-help1"></i>
            </div>
            <div class="ms-3">
              <h6 class="mb-1">Yardıma mı ihtiyacınız var?</h6>
              <small class="text-muted">StockFlow destek merkezi</small>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="col-lg-9">
      <div class="main-card card">
        <div class="card-body p-4">

          <!-- ŞİRKET -->
          <div v-if="activeTab === 'company'">
            <div class="settings-heading">
              <div>
                <h4>Şirket Bilgileri</h4>
                <p>İşletmenizin temel bilgilerini düzenleyin.</p>
              </div>
              <div class="settings-heading-icon">
                <i class="pe-7s-home"></i>
              </div>
            </div>

            <hr />

            <div v-if="companyLoading" class="text-center py-4">
              <div class="spinner-border text-primary"></div>
              <p class="text-muted mt-2">Şirket bilgileri yükleniyor...</p>
            </div>

            <div v-else class="row">
              <div class="col-md-6 mb-3">
                <label class="form-label">Şirket Adı</label>
                <input v-model="form.companyName" class="form-control" />
              </div>

              <div class="col-md-6 mb-3">
                <label class="form-label">Şirket E-postası</label>
                <input v-model="form.companyEmail" type="email" class="form-control" />
              </div>

              <div class="col-md-6 mb-3">
                <label class="form-label">Telefon</label>
                <input v-model="form.companyPhone" class="form-control" />
              </div>

              <div class="col-md-6 mb-3">
                <label class="form-label">Vergi Numarası</label>
                <input v-model="form.taxNumber" class="form-control" />
              </div>

              <div class="col-12 mb-3">
                <label class="form-label">Şirket Adresi</label>
                <textarea v-model="form.address" class="form-control" rows="3"></textarea>
              </div>
            </div>
          </div>

          <!-- SİSTEM -->
          <div v-if="activeTab === 'system'">
            <div class="settings-heading">
              <div>
                <h4>Sistem Tercihleri</h4>
                <p>Uygulamanın genel çalışma tercihlerini belirleyin.</p>
              </div>
              <div class="settings-heading-icon">
                <i class="pe-7s-config"></i>
              </div>
            </div>

            <hr />

            <div class="settings-option">
              <div>
                <h6>Para Birimi</h6>
                <small class="text-muted">Fiyat ve raporlarda kullanılacak para birimi</small>
              </div>
              <select v-model="form.currency" class="form-select settings-select">
                <option value="TRY">Türk Lirası (₺)</option>
                <option value="USD">Amerikan Doları ($)</option>
                <option value="EUR">Euro (€)</option>
              </select>
            </div>

            <div class="settings-option">
              <div>
                <h6>Uygulama Dili</h6>
                <small class="text-muted">Panelde kullanılacak dil</small>
              </div>
              <select v-model="form.language" class="form-select settings-select">
                <option value="tr">Türkçe</option>
                <option value="en">English</option>
              </select>
            </div>

            <div class="settings-option">
              <div>
                <h6>Saat Dilimi</h6>
                <small class="text-muted">Tarih ve saat gösterimi</small>
              </div>
              <select v-model="form.timezone" class="form-select settings-select">
                <option value="Europe/Istanbul">İstanbul (UTC+3)</option>
                <option value="Europe/London">Londra</option>
                <option value="Europe/Berlin">Berlin</option>
              </select>
            </div>

            <div class="settings-option">
              <div>
                <h6>Düşük Stok Uyarısı</h6>
                <small class="text-muted">Bu miktarın altındaki stoklar için uyarı oluştur</small>
              </div>
              <input
                v-model.number="form.lowStockLimit"
                type="number"
                min="1"
                class="form-control settings-select"
              />
            </div>
          </div>

          <!-- BİLDİRİMLER -->
          <div v-if="activeTab === 'notifications'">
            <div class="settings-heading">
              <div>
                <h4>Bildirim Ayarları</h4>
                <p>Hangi durumlarda bildirim almak istediğinizi seçin.</p>
              </div>
              <div class="settings-heading-icon">
                <i class="pe-7s-bell"></i>
              </div>
            </div>

            <hr />

            <div
              v-for="notification in notificationItems"
              :key="notification.key"
              class="settings-option"
            >
              <div>
                <h6>{{ notification.title }}</h6>
                <small class="text-muted">{{ notification.description }}</small>
              </div>

              <div class="form-check form-switch">
                <input
                  v-model="form.notifications[notification.key]"
                  class="form-check-input"
                  type="checkbox"
                  role="switch"
                />
              </div>
            </div>
          </div>

          <!-- PROFİL -->
          <div v-if="activeTab === 'profile'">
            <div class="settings-heading">
              <div>
                <h4>Profil Bilgileri</h4>
                <p>Hesabınıza ait kişisel bilgileri yönetin.</p>
              </div>
              <div class="settings-heading-icon">
                <i class="pe-7s-user"></i>
              </div>
            </div>

            <hr />

            <div class="profile-preview mb-4">
              <div class="profile-avatar">{{ initials }}</div>
              <div>
                <h5 class="mb-1">{{ form.fullName }}</h5>
                <span class="text-muted">Hesap profili</span>
              </div>
            </div>

            <div class="row">
              <div class="col-md-6 mb-3">
                <label class="form-label">Ad Soyad</label>
                <input v-model="form.fullName" class="form-control" autocomplete="name" />
              </div>

              <div class="col-md-6 mb-3">
                <label class="form-label">E-posta</label>
                <input v-model="form.email" type="email" class="form-control" autocomplete="email" />
              </div>

              <div class="col-md-6 mb-3">
                <label class="form-label">Telefon</label>
                <input v-model="form.phone" type="tel" class="form-control" autocomplete="tel" />
              </div>
            </div>
          </div>

          <!-- GÜVENLİK -->
          <div v-if="activeTab === 'security'">
            <div class="settings-heading">
              <div>
                <h4>Güvenlik</h4>
                <p>Hesap şifrenizi güvenli şekilde değiştirin.</p>
              </div>
              <div class="settings-heading-icon">
                <i class="pe-7s-lock"></i>
              </div>
            </div>

            <hr />

            <div class="security-info mb-4">
              <i class="pe-7s-shield"></i>
              <div>
                <h6>Şifre güvenliği</h6>
                <p class="mb-0 text-muted">
                  Yeni şifreniz güvenli şekilde şifrelenerek kaydedilir.
                </p>
              </div>
            </div>

            <div class="col-md-8">
              <div class="mb-3">
                <label class="form-label">Mevcut Şifre</label>
                <input
                  v-model="passwordForm.current_password"
                  type="password"
                  class="form-control"
                  autocomplete="current-password"
                  placeholder="Mevcut şifrenizi girin"
                />
              </div>

              <div class="mb-3">
                <label class="form-label">Yeni Şifre</label>
                <input
                  v-model="passwordForm.new_password"
                  type="password"
                  class="form-control"
                  autocomplete="new-password"
                  placeholder="En az 8 karakter"
                />
              </div>

              <div class="mb-3">
                <label class="form-label">Yeni Şifre Tekrar</label>
                <input
                  v-model="passwordForm.confirm_password"
                  type="password"
                  class="form-control"
                  autocomplete="new-password"
                  placeholder="Yeni şifrenizi tekrar girin"
                />
              </div>

              <button
                class="btn btn-primary mt-2"
                @click="changePassword"
                :disabled="changingPassword"
              >
                <i class="pe-7s-lock me-2"></i>
                {{ changingPassword ? 'Değiştiriliyor...' : 'Şifremi Değiştir' }}
              </button>
            </div>

            <hr class="my-4" />

            <div class="settings-option">
              <div>
                <h6>İki Aşamalı Doğrulama</h6>
                <small class="text-muted">Ek hesap koruması</small>
              </div>
              <span class="badge bg-secondary">Yakında</span>
            </div>

            <div class="settings-option">
              <div>
                <h6>Aktif Oturumlar</h6>
                <small class="text-muted">Hesabınızın açık olduğu cihazlar</small>
              </div>
              <span class="badge bg-secondary">Yakında</span>
            </div>
          </div>

          <!-- ALT KAYDET ALANI -->
          <div
            v-if="activeTab !== 'security'"
            class="settings-footer mt-4 pt-3"
          >
            <span class="text-muted">
              <i class="pe-7s-info me-1"></i>
              Şirket ve profil bilgileri veritabanına, diğer ayarlar bu tarayıcıya kaydedilir.
            </span>

            <button
              class="btn btn-primary"
              @click="saveSettings"
              :disabled="saving || companyLoading"
            >
              {{ saving ? 'Kaydediliyor...' : 'Kaydet' }}
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- BİLDİRİM -->
  <div
    v-if="toast.show"
    class="alert position-fixed shadow"
    :class="toast.type === 'error' ? 'alert-danger' : 'alert-success'"
    style="right: 25px; bottom: 25px; z-index: 9999;"
  >
    <i
      :class="toast.type === 'error' ? 'pe-7s-close-circle' : 'pe-7s-check'"
      class="me-2"
    ></i>
    {{ toast.message }}
  </div>
</template>

<script setup>
import {
  reactive,
  ref,
  computed,
  onBeforeUnmount,
  onMounted
} from 'vue'

import api from '@/services/api'

const activeTab = ref('company')
const saving = ref(false)
const companyLoading = ref(false)
const changingPassword = ref(false)

const passwordForm = reactive({
  current_password: '',
  new_password: '',
  confirm_password: ''
})

const menu = [
  { id: 'company', title: 'Şirket Bilgileri', icon: 'pe-7s-home' },
  { id: 'system', title: 'Sistem Tercihleri', icon: 'pe-7s-config' },
  { id: 'notifications', title: 'Bildirimler', icon: 'pe-7s-bell' }
]

const notificationItems = [
  {
    key: 'lowStock',
    title: 'Düşük Stok Bildirimleri',
    description: 'Stok seviyesi azalan ürünler'
  },
  {
    key: 'newOrder',
    title: 'Yeni Sipariş Bildirimleri',
    description: 'Yeni sipariş oluşturulduğunda'
  },
  {
    key: 'stockMovement',
    title: 'Stok Hareketleri',
    description: 'Stok giriş, çıkış ve transfer işlemleri'
  },
  {
    key: 'email',
    title: 'E-posta Bildirimleri',
    description: 'Bildirimlerin e-posta yoluyla gönderilmesi'
  }
]

const defaultSettings = {
  companyName: '',
  companyEmail: '',
  companyPhone: '',
  taxNumber: '',
  address: '',
  currency: 'TRY',
  language: 'tr',
  timezone: 'Europe/Istanbul',
  lowStockLimit: 10,
  fullName: '',
  email: '',
  phone: '',
  notifications: {
    lowStock: true,
    newOrder: true,
    stockMovement: false,
    email: true
  }
}

function getSavedUser() {
  try {
    return JSON.parse(localStorage.getItem('stockflow_user') || '{}')
  } catch (error) {
    console.error('Kullanıcı bilgisi okunamadı:', error)
    return {}
  }
}

function loadSettings() {
  try {
    const saved = JSON.parse(
      localStorage.getItem('stockflow_settings') || 'null'
    )

    if (!saved || typeof saved !== 'object' || Array.isArray(saved)) {
      return {
        ...defaultSettings,
        notifications: { ...defaultSettings.notifications }
      }
    }

    return {
      ...defaultSettings,
      ...saved,
      notifications: {
        ...defaultSettings.notifications,
        ...(saved.notifications || {})
      }
    }
  } catch (error) {
    console.error('Ayarlar yüklenemedi:', error)

    return {
      ...defaultSettings,
      notifications: { ...defaultSettings.notifications }
    }
  }
}

const form = reactive(loadSettings())

const savedUser = getSavedUser()
form.fullName = savedUser.name || form.fullName
form.email = savedUser.email || form.email
form.phone = savedUser.phone || form.phone || ''

const toast = reactive({
  show: false,
  message: '',
  type: 'success'
})

const initials = computed(() => {
  return form.fullName
    .split(' ')
    .filter(Boolean)
    .map(part => part[0])
    .join('')
    .slice(0, 2)
    .toUpperCase()
})

let toastTimer = null

function showToast(message, type = 'success') {
  toast.message = message
  toast.type = type
  toast.show = true

  clearTimeout(toastTimer)

  toastTimer = setTimeout(() => {
    toast.show = false
    toastTimer = null
  }, 3000)
}

async function loadCompanySettings() {
  companyLoading.value = true

  try {
    const response = await api.get('/settings/company')
    const data = response.data

    form.companyName = data.company_name || ''
    form.companyEmail = data.company_email || ''
    form.companyPhone = data.company_phone || ''
    form.taxNumber = data.tax_number || ''
    form.address = data.address || ''
  } catch (error) {
    console.error('Şirket bilgileri yüklenemedi:', error)

    showToast(
      error.response?.data?.detail || 'Şirket bilgileri yüklenemedi.',
      'error'
    )
  } finally {
    companyLoading.value = false
  }
}

function validateSettings() {
  if (activeTab.value === 'company' && !form.companyName.trim()) {
    showToast('Şirket adı zorunludur.', 'error')
    return false
  }

  if (activeTab.value === 'profile') {
    if (!form.fullName.trim()) {
      showToast('Ad soyad zorunludur.', 'error')
      return false
    }

    if (!form.email.trim()) {
      showToast('E-posta adresi zorunludur.', 'error')
      return false
    }

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) {
      showToast('Geçerli bir e-posta adresi girin.', 'error')
      return false
    }
  }

  if (
    activeTab.value === 'system' &&
    (!Number.isFinite(form.lowStockLimit) || form.lowStockLimit < 1)
  ) {
    showToast('Stok uyarı seviyesi en az 1 olmalıdır.', 'error')
    return false
  }

  return true
}

async function saveCompanySettings() {
  const response = await api.put('/settings/company', {
    company_name: form.companyName.trim(),
    company_email: form.companyEmail.trim() || null,
    company_phone: form.companyPhone.trim() || null,
    tax_number: form.taxNumber.trim() || null,
    address: form.address.trim() || null
  })

  const data = response.data

  form.companyName = data.company_name || ''
  form.companyEmail = data.company_email || ''
  form.companyPhone = data.company_phone || ''
  form.taxNumber = data.tax_number || ''
  form.address = data.address || ''

  showToast('Şirket bilgileri PostgreSQL veritabanına kaydedildi.')
}

async function saveProfile() {
  const user = getSavedUser()

  if (!user.id) {
    showToast('Kullanıcı bilgisi bulunamadı. Yeniden giriş yapın.', 'error')
    return
  }

  const response = await api.put(`/users/${user.id}`, {
    name: form.fullName.trim(),
    email: form.email.trim(),
    phone: form.phone.trim() || null
  })

  const updatedUser = {
    ...user,
    ...response.data
  }

  localStorage.setItem('stockflow_user', JSON.stringify(updatedUser))

  window.dispatchEvent(new Event('stockflow-user-updated'))

  form.fullName = updatedUser.name
  form.email = updatedUser.email
  form.phone = updatedUser.phone || ''

  localStorage.setItem('stockflow_settings', JSON.stringify(form))

  showToast('Profil bilgileriniz veritabanına kaydedildi.')
}

async function changePassword() {
  if (changingPassword.value) return

  if (
    !passwordForm.current_password ||
    !passwordForm.new_password ||
    !passwordForm.confirm_password
  ) {
    showToast('Lütfen bütün şifre alanlarını doldurun.', 'error')
    return
  }

  if (passwordForm.new_password.length < 8) {
    showToast('Yeni şifre en az 8 karakter olmalıdır.', 'error')
    return
  }

  if (passwordForm.new_password !== passwordForm.confirm_password) {
    showToast('Yeni şifreler birbiriyle eşleşmiyor.', 'error')
    return
  }

  if (passwordForm.current_password === passwordForm.new_password) {
    showToast(
      'Yeni şifreniz mevcut şifrenizden farklı olmalıdır.',
      'error'
    )
    return
  }

  changingPassword.value = true

  try {
    const response = await api.post('/auth/change-password', {
      current_password: passwordForm.current_password,
      new_password: passwordForm.new_password
    })

    passwordForm.current_password = ''
    passwordForm.new_password = ''
    passwordForm.confirm_password = ''

    showToast(
      response.data.message || 'Şifreniz başarıyla değiştirildi.'
    )
  } catch (error) {
    console.error('Şifre değiştirilemedi:', error)

    showToast(
      error.response?.data?.detail ||
      'Şifre değiştirme işlemi başarısız.',
      'error'
    )
  } finally {
    changingPassword.value = false
  }
}

async function saveSettings() {
  if (saving.value) return
  if (!validateSettings()) return

  saving.value = true

  try {
    if (activeTab.value === 'company') {
      await saveCompanySettings()
    } else if (activeTab.value === 'profile') {
      await saveProfile()
    } else {
      localStorage.setItem(
        'stockflow_settings',
        JSON.stringify(form)
      )

      showToast('Ayarlar başarıyla kaydedildi.')
    }
  } catch (error) {
    console.error('Ayarlar kaydedilemedi:', error)

    const message =
      error.response?.data?.detail ||
      'Kayıt sırasında bir hata oluştu.'

    showToast(message, 'error')
  } finally {
    saving.value = false
  }
}

onMounted(() => {
  loadCompanySettings()
})

onBeforeUnmount(() => {
  clearTimeout(toastTimer)
})
</script>

<style scoped>
.settings-menu-title {
  padding: 14px 15px 8px;
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 1px;
  color: #a0a5b1;
}

.settings-menu-item {
  width: 100%;
  display: flex;
  align-items: center;
  gap: 12px;
  border: 0;
  background: transparent;
  color: #6c757d;
  padding: 13px 15px;
  border-radius: 6px;
  text-align: left;
  font-size: 13px;
  transition: all .2s ease;
}

.settings-menu-item > i:first-child {
  font-size: 19px;
}

.settings-menu-item:hover {
  background: #f5f6fa;
  color: #3f6ad8;
}

.settings-menu-item.active {
  background: #e8efff;
  color: #3f6ad8;
  font-weight: 600;
}

.settings-menu-item .arrow {
  opacity: 0;
}

.settings-menu-item.active .arrow {
  opacity: 1;
}

.settings-help-icon,
.settings-heading-icon {
  width: 44px;
  height: 44px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #e8efff;
  color: #3f6ad8;
  border-radius: 8px;
  font-size: 23px;
}

.settings-heading {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 22px;
}

.settings-heading h4 {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 6px;
}

.settings-heading p {
  color: #858a96;
  margin-bottom: 0;
  font-size: 13px;
}

.settings-option {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  padding: 19px 0;
  border-bottom: 1px solid #f0f1f4;
}

.settings-option:last-child {
  border-bottom: 0;
}

.settings-option h6 {
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 5px;
}

.settings-option small {
  font-size: 12px;
}

.settings-select {
  max-width: 230px;
}

.profile-preview {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 18px;
  background: #f8f9fc;
  border-radius: 8px;
}

.profile-avatar {
  width: 55px;
  height: 55px;
  border-radius: 50%;
  background: #3f6ad8;
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 19px;
  font-weight: 600;
}

.security-info {
  display: flex;
  align-items: flex-start;
  gap: 15px;
  padding: 20px;
  background: #f8f9fc;
  border-radius: 8px;
}

.security-info > i {
  font-size: 30px;
  color: #3f6ad8;
}

.security-info h6 {
  font-weight: 600;
}

.settings-footer {
  border-top: 1px solid #eee;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
}

@media (max-width: 768px) {
  .settings-select {
    max-width: 150px;
  }

  .settings-option {
    align-items: flex-start;
  }

  .settings-footer {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
