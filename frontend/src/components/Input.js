export function Input({
  className = "",
  disabled = false,
  ...props
}) {
  return (
    <input
      className={`w-full rounded-md border border-gray-300 bg-white px-4 py-2 text-base placeholder-gray-500 focus:border-blue-500 focus:outline-none focus:ring-2 focus:ring-blue-200 disabled:bg-gray-100 disabled:text-gray-500 ${className}`}
      disabled={disabled}
      {...props}
    />
  );
}
