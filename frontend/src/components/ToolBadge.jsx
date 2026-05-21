import React from 'react';

export const ToolBadge = ({ toolName, result }) => {
  if (!toolName) return null;

  const toolDescriptions = {
    log_interaction: '📝 Logged Interaction',
    edit_interaction: '✏️ Edited Fields',
    clear_form: '🗑️ Form Cleared',
    save_interaction: '💾 Saved to Database',
    summarize_interaction: '📋 Summary Generated',
  };

  return (
    <div className="flex items-center gap-2 mt-2">
      <span className="inline-block bg-gradient-to-r from-green-400 to-blue-500 text-white text-xs font-semibold px-3 py-1 rounded-full">
        {toolDescriptions[toolName] || toolName}
      </span>
      {result?.success && (
        <span className="text-green-600 text-xs font-medium">✓ Success</span>
      )}
      {result?.error && (
        <span className="text-red-600 text-xs font-medium">✗ {result.error}</span>
      )}
    </div>
  );
};

export default ToolBadge;
