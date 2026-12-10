
<template>
  <div class="login-page">
    <div class="login-card">
      <div class="login-logo">
        <div class="logo-icon">
          <i class="pe-7s-box2"></i>
        </div>
        <h2>StockFlow</h2>
        <p>Stok ve Depo Yönetim Sistemi</p>
      </div>

      <div class="login-heading">
        <h4>Hoş Geldiniz</h4>
        <p>Devam etmek için hesabınıza giriş yapın.</p>
      </div>

      <form @submit.prevent="login">
        <div class="mb-3">
          <label class="form-label">E-posta Adresi</label>
          <input
            v-model.trim="email"
            type="email"
            class="form-control"
            placeholder="ornek@mail.com"
            autocomplete="username"
            required
          />
        </div>

        <div class="mb-3">
          <label class="form-label">Şifre</label>
          <input
            v-model="password"
            type="password"
            class="form-control"
            placeholder="Şifrenizi girin"
            autocomplete="current-password"
            required
          />
        </div>

        <div v-if="errorMessage" class="alert alert-danger">
          {{ errorMessage }}
        </div>

        <button
          type="submit"
          class="btn btn-primary w-100 login-button"
          :disabled="loading"
        >
          <span
            v-if="loading"
            class="spinner-border spinner-border-sm me-2"
          ></span>
          {{ loading ? 'Giriş yapılıyor...' : 'Giriş Yap' }}
        </button>
      </form>

      <div class="login-footer">
        <span>© {{ new Date().getFullYear() }} StockFlow</span>
        <span>Güvenli Yönetim Paneli</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import api from '@/services/api'
import { useRouter } from 'vue-router'

const router = useRouter()

const email = ref('')
const password = ref('')
const loading = ref(false)
const errorMessage = ref('')

async function login() {
  if (loading.value) return

  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.post('/auth/login', {
      email: email.value,
      password: password.value
    })

    localStorage.setItem('stockflow_token', response.data.access_token)
    localStorage.setItem('stockflow_user', JSON.stringify(response.data.user))

    router.push('/')
  } catch (error) {
    errorMessage.value =
      error.response?.data?.detail ||
      'Giriş yapılamadı. Bilgilerinizi kontrol edin.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 25px;
  background: linear-gradient(135deg, #eef3ff 0%, #f8faff 50%, #e9f0ff 100%);
}

.login-card {
  width: 100%;
  max-width: 430px;
  background: #fff;
  border-radius: 16px;
  padding: 40px;
  box-shadow: 0 15px 50px rgba(35, 55, 95, 0.10);
}

.login-logo {
  text-align: center;
  margin-bottom: 35px;
}

.logo-icon {
  width: 62px;
  height: 62px;
  margin: 0 auto 12px;
  border-radius: 16px;
  background: #eaf0ff;
  color: #3f6ad8;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 35px;
}

.login-logo h2 {
  font-size: 25px;
  font-weight: 800;
  color: #343a40;
  margin-bottom: 5px;
}

.login-logo p,
.login-heading p {
  color: #8a94a6;
  font-size: 13px;
}

.login-heading {
  margin-bottom: 25px;
}

.login-heading h4 {
  font-weight: 700;
  color: #343a40;
  margin-bottom: 7px;
}

.form-label {
  font-size: 13px;
  font-weight: 600;
  color: #515b6b;
}

.form-control {
  min-height: 45px;
  border-radius: 7px;
  font-size: 13px;
}

.login-button {
  min-height: 46px;
  border-radius: 7px;
  font-weight: 600;
  margin-top: 10px;
}

.login-footer {
  display: flex;
  justify-content: space-between;
  gap: 10px;
  margin-top: 30px;
  padding-top: 18px;
  border-top: 1px solid #edf0f4;
  color: #a0a8b5;
  font-size: 10px;
}
</style>
