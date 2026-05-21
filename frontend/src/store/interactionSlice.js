import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import { chatWithAgent } from '../services/api';

// Async thunk for sending chat messages
export const sendMessage = createAsyncThunk(
  'interaction/sendMessage',
  async (message, { getState, rejectWithValue }) => {
    try {
      const { formData } = getState().interaction;
      const response = await chatWithAgent(message, formData);
      return response;
    } catch (error) {
      return rejectWithValue(error.message);
    }
  }
);

const initialState = {
  formData: {
    hcp_name: null,
    interaction_date: null,
    interaction_time: null,
    interaction_type: null,
    product_discussed: null,
    attendees: null,
    topics_discussed: null,
    summarize_from_voice: false,
    brochures_shared: false,
    materials_shared: null,
    samples_distributed: null,
    sentiment: null,
    outcomes: null,
    follow_up_actions: null,
    ai_suggested_followups: null,
    summary: null,
  },
  chatMessages: [],
  loading: false,
  error: null,
  toolUsed: null,
  toolResult: null,
};

const interactionSlice = createSlice({
  name: 'interaction',
  initialState,
  reducers: {
    clearMessages: (state) => {
      state.chatMessages = [];
    },
    setError: (state, action) => {
      state.error = action.payload;
    },
    updateFormField: (state, action) => {
      const { field, value } = action.payload;
      state.formData[field] = value;
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(sendMessage.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(sendMessage.fulfilled, (state, action) => {
        state.loading = false;
        const { assistant_message, form_data, tool_used, tool_result, error } = action.payload;

        // Update form data
        if (form_data) {
          state.formData = form_data;
        }

        // Add to chat messages
        state.chatMessages.push({
          role: 'assistant',
          content: assistant_message,
          tool_used,
          tool_result,
          timestamp: new Date().toISOString(),
        });

        state.toolUsed = tool_used;
        state.toolResult = tool_result;
        state.error = error;
      })
      .addCase(sendMessage.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload || 'Failed to send message';
      });
  },
});

export const { clearMessages, setError, updateFormField } = interactionSlice.actions;
export default interactionSlice.reducer;
