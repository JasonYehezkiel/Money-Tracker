<!-- src/components/LoginForm.vue -->
<template>
  <div class="login-container">
    <form @submit.prevent="login" class="login-form">
      <h2>Money Tracker Login</h2>
      <input 
        v-model="username" 
        type="text" 
        placeholder="Username" 
        required 
      />
      <input 
        v-model="password" 
        type="password" 
        placeholder="Password" 
        required 
      />
      <button type="submit">Login</button>
    </form>
  </div>
</template>

<script>
export default {
  data() {
    return {
      username: '',
      password: ''
    }
  },
  methods: {
    login() {
      // Simulasi harcoded username dan password
      if (this.username === 'admin' && this.password === 'password') {
        localStorage.setItem('isLoggedIn', 'true')
        this.$router.push('/dashboard')
      } else {
        alert('Invalid credentials')
      }
    }
  }
}
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
}
.login-form {
  display: flex;
  flex-direction: column;
  width: 300px;
  gap: 10px;
}
</style>