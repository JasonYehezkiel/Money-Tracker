<!-- src/components/TransactionCard.vue -->
<template>
  <div 
    class="transaction-card" 
    @dblclick="editTransaction"
  >
    <div class="transaction-header">
      <span class="category">{{ categoryName }}</span>
      <span class="amount">Rp {{ formattedAmount }}</span>
    </div>
    <div class="transaction-details">
      <p>{{ transaction.description }}</p>
      <small>{{ formattedDate }}</small>
    </div>
  </div>
</template>

<script>
import { computed } from 'vue'
import { useTransactionStore } from '@/stores/TransactionStore'

export default {
  props: {
    transaction: {
      type: Object,
      required: true
    }
  },
  setup(props, {emit}) {
    const transactionStore = useTransactionStore()

    // Mengambil nama kategori berdasarkan ID kategori transaksi (A-E)
    const categoryName = computed(() => {
      const category = transactionStore.categories.find(
        (c) => c.id === props.transaction.category
      )
      return category ? category.name : 'Unknown'
    })

    // Memformat jumlah transaksi dengan pemisah ribuaan
    const formattedAmount = computed(() => {
      const amount = props.transaction.amount
      return typeof amount === 'number'
        ? amount.toLocaleString()
        : 0
    })

    // Memformat tanggal transaksi menjadi format lokal
    const formattedDate = computed(() => {
      return new Date(props.transaction.date).toLocaleDateString()
    })
    
    // Emit event untuk mengedit transaksi saat kartu diklik dua kali
    const editTransaction = () => {
      emit('edit', props.transaction)
    }
    
    return { 
      categoryName, 
      formattedAmount,
      formattedDate,
      editTransaction 
    }
  },
}
</script>

<style scoped>
.transaction-card {
  display: flex;
  flex-direction: column;
  gap: 10px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 10px;
}
.category-transactions {
  display: flex;
  flex-direction: column;
}

.transaction-header {
  display: flex;
  justify-content: space-between;
  font-weight: bold;
}
.transaction-details {
  margin-top: 5px;
}
</style>