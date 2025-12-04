<!-- src/Views/DashboardView.vue -->
 <template>
  <div class="dashboard">
    <h1>Money Tracker Dashboard</h1>

    <div class="category-filters">
      <h3>Filter Categories</h3>
      <div>
        <label 
          v-for="category in categories" 
          :key="category.id"
        >
        <input 
          type="checkbox"
          :value="category.id" 
          v-model="selectedCategories"
          @change="applyCategoryFilter"
          />
          {{ category.name }}
      </label>
      </div>
    </div>

    <div class="date-range-filter">
      <input 
        type="date"
        v-model="startDate"
        :max="endDate"
        @change="applyDateFilter"
        />
        <input 
        type="date"
        v-model="endDate"
        :min="startDate"
        @change="applyDateFilter"
        />
    </div>

    <div class="categories-overview">
      <div
        v-for="category in categories"
        :key="category.id"
        class="category-card"
        :class="{ 'over-budget': categoryTotal(category.id) > category.budget }"
        >
        <h3>{{ category.name }}</h3>
        <p>Total: Rp. {{ categoryTotal(category.id).toLocaleString() }}</p>
        <p>Budget: Rp. {{ category.budget.toLocaleString() }}</p>
      </div>
    </div>

    <div class="transactions-table">
      <table>
        <thead>
          <tr>
            <th v-for="category in categories" :key="category.id">  
              {{ category.id }}
              <button @click="navigateToTransactionView(category.id)">+</button>
            </th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td v-for="category in categories" :key="category.id">
              <div class="category-transactions">
                <transition-group
                  name="fade"
                  tag="div"
                 >
                  <TransactionCard
                    v-for="transaction in getFilteredTransactions(category.id)"
                    :key="transaction.id"
                    :transaction="transaction"
                    :style="{ backgroundColor: getCategoryColor(category.id) }"
                    @edit="navigateToEditTransaction"
                  />
                </transition-group>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>


    <button @click="logout" class="logout-button">Log Out</button>
  </div>
 </template>

 <script>
 import {ref, onMounted } from 'vue'
 import { useRouter } from 'vue-router'
 import { useTransactionStore } from '@/stores/TransactionStore'
 import TransactionCard from '@/components/TransactionCard.vue'

 export default {
  components: {
    TransactionCard,
  },
  setup() {
    const transactionStore = useTransactionStore()
    const { categories } = transactionStore

    const selectedCategories = ref([])
    const startDate = ref('')
    const endDate = ref('')
    const categoryTotals = ref({})

    const router = useRouter()

    const categoryColors = {
      A: '#fff7cc',
      B: '#e5f7ff',
      C: '#f9e5ff',
      D: '#fff4e5',
      E: '#e5ffe5',
    }

    // Mengambil data transaksi dan total kategori saat komponen dipasang
    onMounted(async() => {
      await transactionStore.fetchTransactions()
      await fetchCategoryTotals()

    })

    // fungsi untuk mendapatkan jumlah totall setiap kategori
    const fetchCategoryTotals = async () => {
      const totalsPromises = categories.map(async (category) => {
        const total = await transactionStore.calculateCategoryTotal(category.id);
        return { categoryId: category.id, total };
      })

      const results = await Promise.all(totalsPromises);
      results.forEach(result => {
        categoryTotals.value[result.categoryId] = result.total;
      })
    }

    const categoryTotal = (categoryId) => {
      return categoryTotals.value[categoryId] || 0;
    }

    const getFilteredTransactions = (categoryId) => {
      const filtered = transactionStore.transactions.filter(
        (transaction) => transaction.category === categoryId
      )
      return filtered
    }

    const getCategoryColor = (categoryId) => {
      return categoryColors[categoryId] || '#f9f9f9'
    }
  

    // Mengaplikasikan filter berdasarkan kategori yang dipilih
    const applyCategoryFilter = async () => {
      if (selectedCategories.value.length === 0) {
        transactionStore.selectedCategories = []
        await transactionStore.fetchTransactions()
      } else {
        transactionStore.selectedCategories = selectedCategories.value
        await transactionStore.fetchFilteredTransactions()
      }
    }

    // Mengaplikasikan filter berdasarkan Date Range
    const applyDateFilter = async () => {
      if (!startDate.value && !endDate.value) {
        transactionStore.startDate = null
        transactionStore.endDate = null
        await transactionStore.fetchTransactions()
      } else {
        transactionStore.startDate = startDate.value
        transactionStore.endDate = endDate.value
        await transactionStore.fetchFilteredTransactions()
      }
    }

    // Navigasi ke tampilan transaksi
    const navigateToTransactionView = () => {
      router.push('/transaction')
    }

    // Navigasi ke tampilan edit transaksi
    const navigateToEditTransaction = (transaction) => {
      router.push({
        path: '/transaction',
        query: { edit: true , transactionId: transaction.id }
      })
    }

    const logout = () => {
      localStorage.removeItem('isLoggedIn')
      router.push('/') // kembali ke login page
    }

    return {
      categories,
      selectedCategories,
      startDate,
      endDate,
      categoryTotal,
      getFilteredTransactions,
      getCategoryColor,
      applyCategoryFilter,
      applyDateFilter,
      navigateToTransactionView,
      navigateToEditTransaction,
      logout
    }
  }
 }
</script>

<style scoped>
.dashboard {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.dashboard h1 {
  margin: 30px 0px;
}

.category-filters {
  margin-bottom: 20px;
  display: flex;
  flex-direction: column;
}

.category-filters h3 {
  margin-bottom: 10px;
}

.category-filters label {
  margin-right: 10px;
}

.date-range-filter {
  display: flex;
  gap: 10px;
  margin-bottom: 10px;
}

.categories-overview {
  display: flex;
  gap: 15px;
  margin-bottom: 20px;
}

.category-card {
  flex: 1;
  border: 1px solid #ddd;
  padding: 15px;
  border-radius: 8px;
  text-align: center;
  transition: background-color 0.3s ease;
}

.category-card.over-budget {
  background-color: #ffdddd;
  border-color: #ff6666;
}

.transactions-table {
  height: 600px;
  max-height: 50vh;
  overflow-y: auto;
  padding: 10px;
  background-color: #f9f9f9;
  border: 1px solid #e0e0e0;
}

.transactions-table table {
  table-layout: fixed;
  width: 100%;
  border-collapse: collapse;
}

.transactions-table th,
.transactions-table td {
  padding: 10px;
  vertical-align: top;
  text-align: center;
  border-bottom: 1px solid #e0e0e0;
}

.transactions-table th {
  background-color: #f2f2f2;
  position: sticky;
  top: 0;
  z-index: 1;
}

.category-transactions {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.fade-enter-active, .fade-leave-active {
  transition: opacity 0.3s ease-in-out;
}
.fade-enter, .fade-leave-to {
  opacity: 0;
}

.transactions-table td {
  height: auto;
  padding: 15px;
}

.transactions-table th button {
  float: right;
  padding: 5px 10px;
  background-color: #4caf50;
  color: #fff;
  border: none;
  border-radius: 5px;
  cursor: pointer;
}

.logout-button {
  margin-top: 20px;
  padding: 10px 20px;
  background-color: #f44336;
  color: #fff;
  border: none;
  border-radius: 5px;
  cursor: pointer;
}
</style>