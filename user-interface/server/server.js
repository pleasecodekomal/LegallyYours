require('dotenv').config();          // ← reads .env
const express   = require('express');
const cors      = require('cors');
const bodyParser = require('body-parser');

const connectDB = require('./config/db');   // ← create this next
const chatRoutes = require('./routes/chatRoutes');


const app  = express();
const PORT = process.env.PORT || 5001;
app.use(express.json())

/* ───────────────  MIDDLEWARE  ─────────────── */
app.use(cors());
app.use(express.json())
app.use(bodyParser.json());

/* ───────────────  DATABASE  ─────────────── */
connectDB();                        // safely does nothing until you add MONGO_URI

/* ───────────────  ROUTES  ─────────────── */
app.get('/', (_req, res) => {
  res.send('🟢 Legal Chatbot Backend is Running');
});

app.use('/api/chat', chatRoutes);

/* ───────────────  START  ─────────────── */
app.listen(PORT, () => {
  console.log(`✅ Server running at ${PORT}`);
});
