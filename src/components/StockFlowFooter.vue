<template>
  <footer class="stockflow-footer">
    <div class="footer-main">
      <div class="footer-brand">
        <div class="brand-logo">
          <i class="pe-7s-box2"></i>
        </div>
        <div>
          <h4>STOCKFLOW</h4>
          <p>Akıllı stok ve depo yönetim platformu</p>
        </div>
      </div>

      <div class="footer-links">
        <a href="/">Genel Bakış</a>
        <a href="/products">Ürünler</a>
        <a href="/warehouses">Depolar</a>
        <a href="/reports">Raporlar</a>
      </div>

      <div class="footer-status">
        <div class="status-indicator">
          <span class="status-dot"></span>
          Sistem Aktif
        </div>
        <span class="version-label">Sürüm 1.0.0</span>
      </div>
    </div>

    <div class="footer-bottom">
      <span>© {{ currentYear }} <strong>StockFlow</strong>. Tüm hakları saklıdır.</span>
      <span class="footer-credit">
        İşletmenizin kontrolü, tek bir yerde.
        <i class="pe-7s-like"></i>
      </span>
    </div>
  </footer>
</template>

<script setup>
const currentYear = new Date().getFullYear()
</script>

<style scoped>
.stockflow-footer {
  margin-top: 30px;
  padding: 25px 30px 18px;
  background: #fff;
  border: 1px solid #e9ecef;
  border-radius: 8px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.025);
}

.footer-main {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 25px;
  padding-bottom: 22px;
}

.footer-brand {
  display: flex;
  align-items: center;
  gap: 13px;
}

.brand-logo {
  width: 45px;
  height: 45px;
  display: flex;
  justify-content: center;
  align-items: center;
  background: #e8f0ff;
  color: #3f6ad8;
  border-radius: 10px;
  font-size: 28px;
}

.footer-brand h4 {
  margin: 0 0 4px;
  color: #343a40;
  font-size: 15px;
  font-weight: 800;
  letter-spacing: 1.2px;
}

.footer-brand p {
  margin: 0;
  color: #8a929a;
  font-size: 12px;
}

.footer-links {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 22px;
}

.footer-links a {
  color: #6c757d;
  text-decoration: none;
  font-size: 13px;
  transition: color .2s ease;
}

.footer-links a:hover {
  color: #3f6ad8;
}

.footer-status {
  display: flex;
  align-items: center;
  gap: 12px;
}

.status-indicator {
  display: flex;
  align-items: center;
  gap: 7px;
  color: #28a745;
  font-size: 12px;
  font-weight: 600;
}

.status-dot {
  width: 8px;
  height: 8px;
  background: #28a745;
  border-radius: 50%;
  box-shadow: 0 0 0 4px rgba(40, 167, 69, .10);
}

.version-label {
  padding: 6px 10px;
  background: #f1f3f5;
  border-radius: 5px;
  color: #6c757d;
  font-size: 11px;
  font-weight: 600;
}

.footer-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
  padding-top: 17px;
  border-top: 1px solid #edf0f2;
  color: #9aa1a8;
  font-size: 12px;
}

.footer-bottom strong {
  color: #495057;
}

.footer-credit {
  display: flex;
  align-items: center;
  gap: 7px;
}

.footer-credit i {
  color: #3f6ad8;
  font-size: 17px;
}

@media (max-width: 768px) {
  .stockflow-footer {
    padding: 20px;
  }

  .footer-main {
    align-items: flex-start;
    flex-direction: column;
  }

  .footer-links {
    gap: 15px;
  }

  .footer-bottom {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
