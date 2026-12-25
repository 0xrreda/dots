vim.g.mapleader = " "

vim.opt.relativenumber = true
vim.opt.number = true
vim.opt.cursorline = true
vim.opt.termguicolors = true
vim.opt.signcolumn = "yes"
vim.opt.swapfile = false

vim.opt.expandtab = true
vim.opt.tabstop = 4
vim.opt.shiftwidth = 4

-- Without a clipboard program, let kitty do the copying
local wayland = vim.env.WAYLAND_DISPLAY and vim.fn.executable("wl-copy") == 1
local x11 = vim.env.DISPLAY and (vim.fn.executable("xclip") == 1 or vim.fn.executable("xsel") == 1)
if not wayland and not x11 then
    vim.g.clipboard = "osc52"
end

vim.keymap.set({ "n", "v" }, "<leader>y", '"+y', { desc = "Copy to the clipboard" })
vim.keymap.set("n", "<leader>cs", "<cmd>nohl<CR>", { desc = "Clear the search highlight" })
vim.keymap.set("v", "J", ":m '>+1<CR>gv=gv", { desc = "Move lines down" })
vim.keymap.set("v", "K", ":m '<-2<CR>gv=gv", { desc = "Move lines up" })
