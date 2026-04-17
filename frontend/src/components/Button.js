export function Button({
  className = "",
  variant = "default",
  size = "md",
  disabled = false,
  ...props
}) {
  const baseClasses = "font-medium rounded-md transition-colors cursor-pointer inline-flex items-center justify-center";
  
  const variants = {
    default: "bg-blue-600 text-white hover:bg-blue-700 disabled:bg-gray-400",
    secondary: "bg-gray-200 text-gray-900 hover:bg-gray-300 disabled:bg-gray-300",
    outline:
      "border border-gray-300 bg-white text-gray-900 hover:bg-gray-50 disabled:bg-gray-100",
  };

  const sizes = {
    sm: "px-3 py-1.5 text-sm",
    md: "px-4 py-2 text-base",
    lg: "px-6 py-3 text-lg",
  };

  return (
    <button
      className={`${baseClasses} ${variants[variant]} ${sizes[size]} ${className}`}
      disabled={disabled}
      {...props}
    />
  );
}
