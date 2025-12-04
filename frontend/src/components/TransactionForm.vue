<!-- src/components/TransactionForm.vue -->
<template>
  <div class="transaction-form">
    <h2>{{ isEditing ? 'Edit Transaction' : 'Add Transaction' }}</h2>
    <form @submit.prevent="submitTransaction">
      <select v-model="form.category" required>
        <option value="" disabled>Select Category</option>
        <option 
          v-for="category in categories" 
          :key="category.id" 
          :value="category.id"
        >
          {{ category.name }}
        </option>
      </select>

      <input
        v-model="form.date"
        type="date"
        placeholder="Date"
        required
      />
      
      <input 
        v-model.number="form.amount" 
        type="number" 
        placeholder="Amount" 
        required 
      />
      
      <textarea 
        v-model="form.description" 
        placeholder="Description" 
        required
      ></textarea>
      
      <button type="submit">
        {{ isEditing ? 'Update' : 'Add' }} Transaction
      </button>
      
      <button 
        v-if="isEditing" 
        type="button" 
        @click="deleteTransaction"
      >
        Delete Transaction
      </button>
    </form>
  </div>
</template>

<script>
import { ref, watch } from 'vue'
import { useTransactionStore } from '@/stores/TransactionStore'

export default {
  props: {
    initialTransaction: {
      type: Object,
      default: null
    }
  },
  setup(props, { emit }) {
    const transactionStore = useTransactionStore()
    const categories = transactionStore.categories
    
    // Inisialisasi form berdasarkan initialTransacton (Edit) atau kosong jika tidak ada (Add)
    const form = ref({
      category: props.initialTransaction?.category || '',
      amount: props.initialTransaction?.amount || null,
      description: props.initialTransaction?.description || '',
      date: props.initialTransaction?.date || new Date().toISOString().slice(0, 10),
    })
    const isEditing = ref(!!props.initialTransaction)

    // Watch digunakan untuk mendeteksi perubahan pada initialTransaction
    watch(() => props.initialTransaction, (newVal) => {
      if (newVal) {
        // Update form saat transaksi yang ada diubah
        form.value = {
          category: newVal.category,
          amount: newVal.amount,
          description: newVal.description,
          date: newVal.date,
        }
        isEditing.value = true
      } else {
        form.value = {
          category: '',
          amount: null,
          description: '',
          date: new Date().toISOString().slice(0, 10),
        }
        isEditing.value = false
      }
    }, { immediate: true })
    
    // fungsi untuk menerima data transaksi, baik Adding atau Editing
    const submitTransaction = () => {
      if (form.value.amount <= 0) {
        alert('Amount should be greater than zero.')
      }

      if (!form.value.description.trim()) {
        alert('Description cannot be empty.')
      } 
      if (isEditing.value) {
        transactionStore.editTransaction(
          props.initialTransaction.id, 
          form.value
        )
      } else {
        transactionStore.addTransaction(form.value)
      }
      emit('close') // Emit close event setelah transaksi disubmit
    }
    
    const deleteTransaction = () => {
      transactionStore.deleteTransaction(props.initialTransaction.id)
      emit('close') // Emit close event setelah transaksi dihapus
    }
    
    return {
      form,
      categories,
      isEditing,
      submitTransaction,
      deleteTransaction
    }
  }
}
</script>

<style scoped>
.transaction-form {
  max-width: 400px;
  margin: 0 auto;
  padding: 20px;
}
.transaction-form form {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.transaction-form h2 {
  margin-bottom: 20px;
}

.edit-button {
  background-color: #ffc107;
  border: none;
  padding: 5px 10px;
  border-radius: 3px;
  cursor: pointer;
  margin-top: 5px;
  color: #fff;
  font-size: 0.9em;
}
</style>