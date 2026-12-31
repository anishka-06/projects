
function Login() {
  return (
    <div className="login-page">
      <h1>Welcome to CivicCare</h1>

      <p>Login to your account</p>

      <form>
        <label>Email Address</label>
        <input
          type="email"
          placeholder="Enter your email"
        />

        <label>Password</label>
        <input
          type="password"
          placeholder="Enter your password"
        />

        <button type="submit">Login</button>

        <p>Don't have an account? Register here.</p>
      </form>
    </div>
  );
}

export default Login;
