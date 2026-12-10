
<template>
  <div class="header-user-area d-flex align-items-center">
    <div class="header-btn-lg d-flex align-items-center">
      <div class="widget-content p-0">
        <div class="d-flex align-items-center">

          <!-- Kullanıcı Profili -->
          <div class="d-flex align-items-center profile-section">
            <b-dropdown
              variant="link"
              no-caret
              right
              class="p-0 border-0 bg-transparent profile-dropdown"
              menu-class="dropdown-menu-lg"
            >
              <template #button-content>
                <div class="d-flex align-items-center">
                  <div class="icon-wrapper icon-wrapper-alt rounded-circle">
                    <img
                      width="42"
                      height="42"
                      class="rounded-circle"
                      src="@/assets/images/avatars/1.jpg"
                      alt="User Avatar"
                    />
                  </div>

                  <span class="dropdown-chevron">
                    <font-awesome-icon :icon="['fas', 'chevron-down']" />
                  </span>
                </div>
              </template>

              <b-dropdown-header>
                {{ user.name }}
              </b-dropdown-header>

              <b-dropdown-item @click="handleMenuAction('settings')">
                <font-awesome-icon :icon="['fas', 'cog']" class="mr-2" />
                Ayarlar
              </b-dropdown-item>

              <b-dropdown-divider />

              <b-dropdown-item @click="handleMenuAction('logout')">
                <font-awesome-icon :icon="['fas', 'sign-out-alt']" class="mr-2" />
                Çıkış Yap
              </b-dropdown-item>
            </b-dropdown>

            <!-- Kullanıcı Bilgileri -->
            <div class="header-user-info">
              <div class="widget-heading">{{ user.name }}</div>
              <div class="widget-subheading">{{ user.role }}</div>
            </div>
          </div>

          <!-- Küçük Takvim -->
          <div class="calendar-container">
            <b-button
              id="calendar-btn"
              variant="info"
              size="sm"
              class="btn-shadow calendar-toggle"
              @click="toggleCalendar"
            >
              <font-awesome-icon icon="calendar-alt" />
            </b-button>

            <div v-if="calendarOpen" class="mini-calendar">
              <div class="calendar-header">
                <button class="month-nav" @click="changeMonth(-1)">
                  <font-awesome-icon icon="chevron-left" />
                </button>

                <strong>{{ monthTitle }}</strong>

                <button class="month-nav" @click="changeMonth(1)">
                  <font-awesome-icon icon="chevron-right" />
                </button>
              </div>

              <div class="calendar-weekdays">
                <span v-for="day in weekdays" :key="day">
                  {{ day }}
                </span>
              </div>

              <div class="calendar-days">
                <button
                  v-for="(day, index) in calendarDays"
                  :key="index"
                  class="calendar-day"
                  :class="{
                    'other-month': !day.currentMonth,
                    'today': day.isToday,
                    'selected': day.isSelected
                  }"
                  @click="selectDate(day.date)"
                >
                  {{ day.number }}
                </button>
              </div>

              <div class="calendar-footer">
                <span>Seçilen tarih:</span>
                <strong>{{ selectedDateText }}</strong>
                <button @click="goToToday">Bugün</button>
              </div>
            </div>
          </div>

        </div>
      </div>
    </div>
  </div>
</template>

<script>
import {
  defineComponent,
  ref,
  computed,
  onMounted,
  onBeforeUnmount
} from 'vue'
import { useRouter } from 'vue-router'

export default defineComponent({
  name: 'HeaderUserArea',

  setup() {
    const router = useRouter()

    const user = ref({
      name: 'Kullanıcı',
      role: 'employee'
    })

    // Kullanıcı bilgilerini localStorage üzerinden yenile
    function refreshUser() {
      try {
        const savedUser = JSON.parse(
          localStorage.getItem('stockflow_user') || '{}'
        )

        user.value = {
          name: savedUser.name || 'Kullanıcı',
          role: savedUser.role || 'employee'
        }
      } catch (error) {
        console.error('Kullanıcı bilgileri okunamadı:', error)
      }
    }

    // Aynı sekmedeki profil güncellemelerini dinle
    function handleUserUpdate() {
      refreshUser()
    }

    // Diğer sekmelerdeki localStorage değişikliklerini dinle
    function handleStorageChange(event) {
      if (event.key === 'stockflow_user') {
        refreshUser()
      }
    }

    onMounted(() => {
      refreshUser()
      window.addEventListener(
        'stockflow-user-updated',
        handleUserUpdate
      )
      window.addEventListener('storage', handleStorageChange)
    })

    onBeforeUnmount(() => {
      window.removeEventListener(
        'stockflow-user-updated',
        handleUserUpdate
      )
      window.removeEventListener('storage', handleStorageChange)
    })

    const calendarOpen = ref(false)

    const today = new Date()

    const displayedMonth = ref(
      new Date(today.getFullYear(), today.getMonth(), 1)
    )

    const selectedDate = ref(
      new Date(today.getFullYear(), today.getMonth(), today.getDate())
    )

    const weekdays = ['Pzt', 'Sal', 'Çar', 'Per', 'Cum', 'Cmt', 'Paz']

    const monthTitle = computed(() => {
      return displayedMonth.value.toLocaleDateString('tr-TR', {
        month: 'long',
        year: 'numeric'
      })
    })

    const calendarDays = computed(() => {
      const year = displayedMonth.value.getFullYear()
      const month = displayedMonth.value.getMonth()

      const firstDay = new Date(year, month, 1)
      const offset = (firstDay.getDay() + 6) % 7

      const startDate = new Date(year, month, 1 - offset)

      const todayKey = dateKey(today)
      const selectedKey = dateKey(selectedDate.value)

      return Array.from({ length: 42 }, (_, index) => {
        const date = new Date(startDate)
        date.setDate(startDate.getDate() + index)

        const key = dateKey(date)

        return {
          date,
          number: date.getDate(),
          currentMonth: date.getMonth() === month,
          isToday: key === todayKey,
          isSelected: key === selectedKey
        }
      })
    })

    const selectedDateText = computed(() => {
      return selectedDate.value.toLocaleDateString('tr-TR', {
        day: 'numeric',
        month: 'long',
        year: 'numeric'
      })
    })

    function dateKey(date) {
      return [
        date.getFullYear(),
        date.getMonth(),
        date.getDate()
      ].join('-')
    }

    function toggleCalendar() {
      calendarOpen.value = !calendarOpen.value
    }

    function changeMonth(direction) {
      displayedMonth.value = new Date(
        displayedMonth.value.getFullYear(),
        displayedMonth.value.getMonth() + direction,
        1
      )
    }

    function selectDate(date) {
      selectedDate.value = new Date(
        date.getFullYear(),
        date.getMonth(),
        date.getDate()
      )

      displayedMonth.value = new Date(
        date.getFullYear(),
        date.getMonth(),
        1
      )
    }

    function goToToday() {
      const now = new Date()

      selectedDate.value = new Date(
        now.getFullYear(),
        now.getMonth(),
        now.getDate()
      )

      displayedMonth.value = new Date(
        now.getFullYear(),
        now.getMonth(),
        1
      )
    }

    function handleMenuAction(action) {
      if (action === 'settings') {
        router.push('/settings')
      }

      if (action === 'logout') {
        localStorage.removeItem('stockflow_token')
        localStorage.removeItem('stockflow_user')
        router.replace('/login')
      }
    }

    return {
      user,
      calendarOpen,
      weekdays,
      monthTitle,
      calendarDays,
      selectedDateText,
      toggleCalendar,
      changeMonth,
      selectDate,
      goToToday,
      handleMenuAction
    }
  }
})
</script>

<style scoped>
.profile-section {
  gap: 4px;
}

.profile-dropdown {
  margin: 0 !important;
  padding: 0 !important;
}

.profile-dropdown .dropdown-toggle::after {
  display: none !important;
}

.header-user-info {
  margin: 0 !important;
  padding: 0 !important;
}

.dropdown-chevron {
  color: #6c757d;
  font-size: 12px;
  display: flex;
  align-items: center;
  transition: all 0.15s ease-in-out;
  margin-left: 4px;
}

.dropdown-chevron svg {
  width: 12px;
  height: 12px;
}

.dropdown:hover .dropdown-chevron,
.btn-group:hover .dropdown-chevron {
  color: #495057;
  transform: translateY(1px);
}

.widget-heading,
.widget-subheading {
  margin: 0;
  padding: 0;
  line-height: 1.2;
}

.calendar-container {
  position: relative;
  margin-left: 24px;
}

.calendar-toggle {
  width: 34px;
  height: 34px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.mini-calendar {
  position: absolute;
  top: 45px;
  right: 0;
  width: 280px;
  padding: 15px;
  background: #fff;
  border: 1px solid #e8eaf0;
  border-radius: 12px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.14);
  z-index: 9999;
  color: #343a40;
}

.calendar-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
  text-transform: capitalize;
}

.month-nav {
  width: 28px;
  height: 28px;
  border: none;
  border-radius: 6px;
  background: #f2f4f8;
  color: #495057;
  cursor: pointer;
}

.month-nav:hover {
  background: #e3e8f0;
}

.calendar-weekdays,
.calendar-days {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  text-align: center;
}

.calendar-weekdays {
  margin-bottom: 8px;
  color: #9299a5;
  font-size: 11px;
  font-weight: 600;
}

.calendar-day {
  height: 32px;
  margin: 2px;
  border: none;
  border-radius: 7px;
  background: transparent;
  color: #495057;
  font-size: 12px;
  cursor: pointer;
}

.calendar-day:hover {
  background: #edf2ff;
  color: #3f6ad8;
}

.calendar-day.other-month {
  color: #c5c9d0;
}

.calendar-day.today {
  border: 1px solid #3f6ad8;
  color: #3f6ad8;
  font-weight: 700;
}

.calendar-day.selected {
  background: #3f6ad8;
  color: #fff;
}

.calendar-footer {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 5px;
  margin-top: 12px;
  padding-top: 12px;
  border-top: 1px solid #edf0f4;
  font-size: 11px;
}

.calendar-footer span {
  color: #9299a5;
}

.calendar-footer strong {
  color: #343a40;
}

.calendar-footer button {
  margin-left: auto;
  border: none;
  background: transparent;
  color: #3f6ad8;
  font-weight: 600;
  cursor: pointer;
  font-size: 11px;
}
</style>
