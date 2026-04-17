import { useState, useEffect, useCallback, useRef } from "react";
import axios from "axios";
import { Send } from "lucide-react";
import { Card } from "./components/Card";
import { CardContent } from "./components/CardContent";
import { Button } from "./components/Button";
import { Input } from "./components/Input";
import { LeadForm } from "./components/LeadForm";

const API_BASE = process.env.REACT_APP_API_BASE || "http://localhost:8000";

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [showLeadForm, setShowLeadForm] = useState(false);
  const hasStarted = useRef(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const sendMessage = useCallback(
    async (customText) => {
      const text = customText || input;
      if (!text) return;

      // Show lead capture form only when the user clicks the form button
      if (text.toLowerCase() === "proceed to form") {
        setMessages((prev) => [...prev, { sender: "user", text }]);
        setShowLeadForm(true);
        setInput("");
        setLoading(false);
        return;
      }

      setLoading(true);

      if (text !== "start") {
        setMessages((prev) => [...prev, { sender: "user", text }]);
      }

      try {
        const res = await axios.post(`${API_BASE}/chat`, {
          message: text,
        });

        const botMsg = {
          sender: "bot",
          text: res?.data?.text || "Something went wrong",
          options: res?.data?.options || [],
        };

        setMessages((prev) => [...prev, botMsg]);
      } catch (error) {
        setMessages((prev) => [
          ...prev,
          { sender: "bot", text: "Error: " + error.message },
        ]);
      }

      setInput("");
      setLoading(false);
    },
    [input]
  );

  useEffect(() => {
    if (!hasStarted.current) {
      hasStarted.current = true;
      sendMessage("start");
    }
  }, [sendMessage]);

  const handleSend = () => {
    sendMessage();
  };

  const handleKeyPress = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="flex h-screen flex-col bg-gradient-to-b from-blue-50 to-slate-100">
      {/* Header */}
      <div className="border-b border-slate-200 bg-white shadow-sm">
        <div className="mx-auto max-w-4xl px-4 py-4 sm:px-6 lg:px-8">
          <h1 className="text-2xl font-bold text-slate-900 sm:text-3xl">
            💱 Forex AI Chatbot
          </h1>
          <p className="mt-1 text-sm text-slate-600">
            Your guide to forex trading and market insights
          </p>
        </div>
      </div>

      {/* Messages Container */}
      <div className="flex-1 overflow-y-auto">
        <div className="mx-auto max-w-4xl px-4 py-4 sm:px-6 lg:px-8">
          <div className="space-y-4">
            {messages.map((msg, i) => (
              <div
                key={i}
                className={`flex ${
                  msg.sender === "user" ? "justify-end" : "justify-start"
                }`}
              >
                <Card
                  className={`max-w-xs shadow-md sm:max-w-sm md:max-w-md lg:max-w-lg ${
                    msg.sender === "user"
                      ? "bg-blue-600 text-white"
                      : "bg-white text-slate-900"
                  }`}
                >
                  <CardContent className="p-4">
                    <p className="text-sm leading-relaxed sm:text-base">
                      {msg.text}
                    </p>

                    {/* Buttons */}
                    {msg.options && msg.options.length > 0 && (
                      <div className="mt-3 flex flex-wrap gap-2">
                        {msg.options.map((opt, idx) => (
                          <Button
                            key={idx}
                            onClick={() => sendMessage(opt)}
                            variant={
                              msg.sender === "user" ? "secondary" : "outline"
                            }
                            size="sm"
                            disabled={loading}
                            className="text-xs sm:text-sm"
                          >
                            {opt}
                          </Button>
                        ))}
                      </div>
                    )}
                  </CardContent>
                </Card>
              </div>
            ))}

            {loading && (
              <div className="flex justify-start">
                <Card className="bg-white">
                  <CardContent className="p-4">
                    <div className="flex space-x-2">
                      <div className="h-2 w-2 animate-bounce rounded-full bg-slate-400"></div>
                      <div className="animation-delay-200 h-2 w-2 animate-bounce rounded-full bg-slate-400"></div>
                      <div className="animation-delay-400 h-2 w-2 animate-bounce rounded-full bg-slate-400"></div>
                    </div>
                  </CardContent>
                </Card>
              </div>
            )}

            {showLeadForm && (
              <div className="flex justify-start">
                <div className="w-full">
                  <LeadForm 
                    onSubmit={() => setShowLeadForm(false)}
                    onCancel={() => setShowLeadForm(false)}
                  />
                </div>
              </div>
            )}

            <div ref={messagesEndRef} />
          </div>
        </div>
      </div>

      {/* Input Area */}
      {!showLeadForm && (
      <div className="border-t border-slate-200 bg-white shadow-lg">
        <div className="mx-auto max-w-4xl px-4 py-4 sm:px-6 lg:px-8">
          <div className="flex gap-3">
            <Input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Ask me about forex trading..."
              disabled={loading}
              className="flex-1"
            />
            <Button
              onClick={handleSend}
              disabled={loading || !input.trim()}
              className="gap-2 px-4 sm:px-6"
            >
              <Send className="h-4 w-4" />
              <span className="hidden sm:inline">Send</span>
            </Button>
          </div>
        </div>
      </div>
      )}
    </div>
  );
}

export default App;