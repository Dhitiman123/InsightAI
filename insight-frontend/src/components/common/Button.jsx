export default function Button({ children, ...props }) {
  return (
    <button
      className="
                w-full
                bg-blue-600
                hover:bg-blue-700
                text-white
                rounded-lg
                py-3
                transition
                cursor-pointer
            "
      {...props}
    >
      {children}
    </button>
  );
}
