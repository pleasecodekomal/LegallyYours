const axios = require('axios');
const Chat = require('../models/Chat');

const getResponse = async (req, res) => {
  try {
    const { message } = req.body;
    if (!message) return res.status(400).json({ error: 'Message is required' });

    // 💬 Save user message
    await Chat.create({ sender: 'user', message });

    // 🔍 Call FastAPI's /ask endpoint
      const { data } = await axios.post(`${process.env.FASTAPI_URL}/ask`, {
      query: message,
      top_k: 1,
    });

    const intent = data.intent;
    const confidence = data.confidence;
    const similar_query = data.similar_query;
    const flan_response = data.flan_response;

    // 🧠 Build full bot message
    const reply = `
🧠 Intent: ${intent}
📊 Confidence: ${(confidence * 100).toFixed(2)}%
🔍 Similar Query: ${similar_query || 'N/A'}
📜 Response: ${flan_response}
    `.trim();

    // 🤖 Save bot message
    await Chat.create({ sender: 'bot', message: reply });

    // 📨 Send bot reply to frontend
    return res.status(200).json({ reply });

  } catch (err) {
    console.error('❌ Chat Controller Error:', err.message);
    return res.status(500).json({ error: 'Internal Server Error' });
  }
};

module.exports = { getResponse };
