import { useState } from "react";
import axios from "axios";
import { Button } from "./Button";
import { Input } from "./Input";

export function LeadForm({ onSubmit, onCancel }) {
  const [email, setEmail] = useState("");
  const [phone, setPhone] = useState("");
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [submitted, setSubmitted] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      const res = await axios.post("/api/capture-lead", {
        email,
        phone,
        question,
      });

      if (res.status === 200) {
        setSubmitted(true);
        if (onSubmit) onSubmit();
      }
    } catch (error) {
      alert("Error submitting form: " + error.message);
    } finally {
      setLoading(false);
    }
  };

  if (submitted) {
    return (
      <div className="space-y-4 rounded-lg bg-green-50 p-6 border border-green-200">
        <h3 className="text-lg font-bold text-green-900">✅ Got It!</h3>
        <p className="text-green-800">
          Check your email for:<br/>
          📧 Calendar link to pick your time<br/>
          📞 Expert will call you at scheduled time<br/>
          📚 Quick prep guide for the call
        </p>
        <p className="text-sm text-green-700">
          See you on the call! 🚀
        </p>
        <Button onClick={onCancel} className="w-full">
          Back to Chat
        </Button>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4 rounded-lg bg-gray-50 p-6 border border-gray-200">
      <h3 className="text-lg font-bold text-gray-900">Book Your Strategy Call</h3>
      
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          📧 Your Email *
        </label>
        <Input
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          placeholder="your@email.com"
          required
          disabled={loading}
        />
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          📱 Your Phone (optional)
        </label>
        <Input
          type="tel"
          value={phone}
          onChange={(e) => setPhone(e.target.value)}
          placeholder="+1 (555) 123-4567"
          disabled={loading}
        />
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-700 mb-2">
          💬 Your Biggest Question About Forex *
        </label>
        <textarea
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="What's your main concern or question?"
          required
          disabled={loading}
          className="w-full rounded-md border border-gray-300 bg-white px-4 py-2 text-base placeholder-gray-500 focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-200 disabled:bg-gray-100 disabled:text-gray-500"
          rows="4"
        />
      </div>

      <div className="flex gap-2">
        <Button
          type="submit"
          disabled={loading || !email || !question}
          className="flex-1"
        >
          {loading ? "Booking..." : "Book 15-Minute Call"}
        </Button>
        <Button
          type="button"
          variant="outline"
          onClick={onCancel}
          disabled={loading}
          className="flex-1"
        >
          Cancel
        </Button>
      </div>

      <p className="text-xs text-gray-600">
        ✓ We'll send you a calendar link<br/>
        ✓ Expert will call at your chosen time<br/>
        ✓ 15 minutes, no pressure, no pushy sales
      </p>
    </form>
  );
}
