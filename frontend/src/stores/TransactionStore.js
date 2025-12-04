import { defineStore } from 'pinia'
import axios from 'axios'

export const useTransactionStore = defineStore('transaction', {
    state: () => ({
        transactions: [],
        categories: [
            {id: 'A', name: 'Food', budget: 500000},
            {id: 'B', name: 'Transport', budget: 300000},
            {id: 'C', name: 'Entertainment', budget: 250000},
            {id: 'D', name: 'Utilities', budget: 400000},
            {id: 'E', name: 'Others', budget: 200000}
        ],
        selectedCategories: [],
        startDate: '',
        endDate: ''
    }),
    actions: {
        async fetchTransactions() {
            try {
                const response = await axios.get('http://localhost:5000/api/transactions');
                this.transactions = response.data;
            } catch (error) {
                console.error("Error fetching transactions:", error);
            }
        },
        async addTransaction(transaction) {
            try {
                const response = await axios.post('http://localhost:5000/api/transactions', transaction);
                this.transactions.push(response.data);
            } catch (error) {
                console.error("Error adding transaction:", error);
            }
        },
        async editTransaction(id, updatedTransaction) {
            try {
                const response = await axios.put(`http://localhost:5000/api/transactions/${id}`, updatedTransaction);
                const index = this.transactions.findIndex(t => t.id == id);
                if (index !== -1) {
                    this.transactions[index] = response.data;
                }
            } catch (error) {
                console.error("Error editing transaction", error);
            }
        },
        async deleteTransaction(id) {
            try {
                await axios.delete(`http://localhost:5000/api/transactions/${id}`);
                this.transactions = this.transactions.filter(t => t.id !== id);
            } catch (error) {
                console.error("Error deleting transcation:", error);
            }
        },

        async fetchFilteredTransactions() {
            try {
                const response = await axios.get('http://localhost:5000/api/transactions/filter', {
                    params: {
                        categories: this.selectedCategories.length > 0 ? this.selectedCategories.join(',') : null,
                        startDate: this.startDate || null,
                        endDate: this.endDate || null
                    }
                });
                this.transactions = response.data;
            } catch (error) {
                console.error("Error fetching filtered transactions:", error);
            }
        },

        async calculateCategoryTotal(categoryId) {
            try {
                const response = await axios.get('http://localhost:5000/api/transactions/category-total', {
                    params: { categoryId }
                });
                return parseFloat(response.data.total);
            } catch (error) {
                console.error("Error calculating category total:", error);
            }
        },
    },
    getters: {filteredTransactions() {
        let filtered = this.transactions;
      
        if (this.selectedCategories.length > 0) {
          filtered = filtered.filter(t =>
            this.selectedCategories.includes(t.category)
          );
        }
      
        if (this.startDate && this.endDate) {
          filtered = filtered.filter(t => 
            new Date(t.date) >= new Date(this.startDate) &&
            new Date(t.date) <= new Date(this.endDate)
          );
        }
      
        return filtered;
      }
      
    }
})