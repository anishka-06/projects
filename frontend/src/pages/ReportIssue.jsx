
function ReportIssue() {
  return (
    <div className="report-page">
      <h1>Report a Public Issue</h1>

      <p>Help us improve your community by reporting an issue.</p>

      <form>
        <label>Issue Title</label>
        <input
          type="text"
          placeholder="Enter issue title"
        />

        <label>Issue Category</label>
        <select>
          <option>Select Category</option>
          <option>Road Damage</option>
          <option>Garbage</option>
          <option>Water Leakage</option>
          <option>Street Light</option>
          <option>Other</option>
        </select>

        <label>Description</label>
        <textarea placeholder="Describe the issue"></textarea>

        <label>Location</label>
        <input
          type="text"
          placeholder="Enter location"
        />

        <label>Upload Photo</label>
        <input type="file" accept="image/*" />

        <button type="submit">Submit Issue</button>
      </form>
    </div>
  );
}

export default ReportIssue;
