<!-- src/Views/TransactionView.vue -->
<template>
  <div class="transaction-view-container">
    <div class="transaction-view">
      <TransactionForm
        :initial-transaction="initialTransaction"
        @close="navigateBack"
      />

      <button class="cancel-button" @click="navigateBack">
        Back to Dashboard
      </button>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useRouter } from 'vue-router'
import TransactionForm from '@/components/TransactionForm.vue'
import { useTransactionStore } from '@/stores/TransactionStore'

export default {
  components: {
    TransactionForm,
  },

  setup() {
    const transactionStore = useTransactionStore()
    const initialTransaction = ref(null);
    const router = useRouter()
    const route = useRoute()

    onMounted( () => {
      // Ketika komponen dimuat, periksa apakah ada query parameter 'transactionId'
      const transactionId = route.query.transactionId
      if (transactionId) {
        // Cari transaksi berdasarkan ID dari store
        const transaction = transactionStore.transactions.find(t => t.id === Number(transactionId));
        if (transaction) {
          initialTransaction.value = transaction
        } else {
          console.error('Transaction not found')
        }
      }
    })

    const navigateBack = () => {
      router.push('/dashboard')
    }

    return {
      initialTransaction,
      navigateBack,
    }
  }
}
</script>

<style scoped>
.transaction-view-container {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
}
.transaction-view {
  max-width: 600px;
  width: 60%;
  padding: 20px;
  border: 1px solid #ddd;
  border-radius: 8px;
  background-color: #f9f9f9;
  text-align: center;
}
</style>
