import React from 'react';

const fieldLabels = {
  hcp_name: 'HCP Name',
  interaction_date: 'Date',
  interaction_time: 'Time',
  interaction_type: 'Type',
  product_discussed: 'Product',
  attendees: 'Attendees',
  topics_discussed: 'Topics',
  brochures_shared: 'Brochures Shared',
  materials_shared: 'Materials',
  samples_distributed: 'Samples',
  sentiment: 'Sentiment',
  outcomes: 'Outcomes',
  follow_up_actions: 'Follow-up',
  ai_suggested_followups: 'AI Follow-ups',
  summary: 'Summary',
};

const toolTitles = {
  log_interaction: 'Interaction logged successfully',
  edit_interaction: 'Interaction updated',
  clear_form: 'Form cleared',
  save_interaction: 'Interaction saved',
  summarize_interaction: 'Summary generated',
};

const formatValue = (value) => {
  if (value === null || value === undefined || value === '' || value === false) return null;
  if (typeof value === 'boolean') return value ? 'Yes' : 'No';
  return String(value);
};

export const ChatMessage = ({ message, isUser }) => {
  const { content, tool_used, tool_result } = message;
  const isError = Boolean(tool_result?.error);
  const isSuccess = Boolean(tool_result?.success);
  const title = toolTitles[tool_used];

  if (isUser) {
    return (
      <div className="mb-4 flex justify-start">
        <div className="max-w-[95%] rounded-lg border-l-4 border-[#1687e8] bg-[#f3f4f6] px-4 py-3 text-sm leading-6 text-[#27272a] shadow-sm">
          {content}
        </div>
      </div>
    );
  }

  const populatedFields = Object.entries(tool_result?.form_data || {})
    .map(([key, value]) => [fieldLabels[key] || key, formatValue(value)])
    .filter(([, value]) => value)
    .slice(0, 6);

  return (
    <div className="mb-4 flex justify-start">
      <div
        className={`max-w-[95%] rounded-lg border px-4 py-3 text-sm leading-6 shadow-sm ${
          isError
            ? 'border-[#fecaca] bg-[#fef2f2] text-[#7f1d1d]'
            : isSuccess
              ? 'border-[#bbf7d0] bg-[#dcfce7] text-[#14532d]'
              : 'border-[#bae6fd] bg-[#e0f2fe] text-[#0c4a6e]'
        }`}
      >
        {title && <div className="mb-1 font-bold">{title}</div>}
        <p>{content}</p>

        {populatedFields.length > 0 && (
          <div className="mt-3 grid gap-1.5 border-t border-current/10 pt-3">
            {populatedFields.map(([label, value]) => (
              <div key={label} className="grid grid-cols-[110px_minmax(0,1fr)] gap-2">
                <span className="font-semibold">{label}</span>
                <span className="break-words">{value}</span>
              </div>
            ))}
          </div>
        )}

        {tool_used === 'log_interaction' && isSuccess && (
          <p className="mt-3">
            Would you like me to suggest a specific follow-up action, such as scheduling a meeting or sending clinical data?
          </p>
        )}
      </div>
    </div>
  );
};

export default ChatMessage;
