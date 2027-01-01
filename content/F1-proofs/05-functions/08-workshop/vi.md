---
title: Một buổi tối sau quầy gửi áo
form: 2
quote: "Xin quý khách chỉ mang áo của mình về. Áo của người khác cũng nhớ nhà."
by: "Tấm biển trên lối ra của nhà hát"
---

Tối Chủ nhật, vở diễn kéo dài ba tiếng, và cho đến bài hát cuối cùng thì phòng gửi áo không có việc gì làm. Đêm nay là đêm cuối của ông Loxenn sau năm mươi năm. Ông ngồi trên quầy, đung đưa chân. Cạnh ông là những thứ còn lại sau cả tuần: một thanh treo nhỏ, một túi đậu khô xin ở nhà bếp và hai con xúc xắc lấy ra từ một túi áo thủng. Ai đang ngồi đợi thì cứ lấy ra mà thử.

## Phòng thí nghiệm

### 1. Xin đúng một lỗi

Ông Loxenn đã thấy đủ kiểu lộn xộn, chỉ trừ một kiểu. Ông muốn thấy ba chiếc áo trên ba cái móc mà chỉ có một lỗi: có móc chung nhưng không có móc trống, hoặc có móc trống nhưng không có móc chung. Mỗi chiếc áo phải treo ở đúng một móc.

::: {.play #one-fault}
![](figs/01-vi.svg)

**Bạn có tạo được đúng một lỗi không?** Hãy nói to "được" hay "không được" trước khi bắt đầu, rồi mới thử.

Trên giấy thì làm như sau. Vẽ ba cái móc, cắt ba chiếc áo bằng giấy và ghi chữ A, B, C. Đặt mỗi chiếc áo vào một móc rồi hỏi hai câu: có móc nào chung không, có móc nào trống không? Khi đã thử chán, hãy vẽ thêm một cái móc hoặc cắt thêm một chiếc áo.
:::

Đoán xong rồi hãy đọc tiếp. Bảng này đếm tất cả các cách treo.

| Số áo và số móc | Tất cả các cách | Không lỗi | Một lỗi | Cả hai lỗi |
|---|---:|---:|---:|---:|
| 3 áo, 3 móc | 27 | 6 | **0** | 21 |
| 3 áo, 4 móc | 64 | 0 | 24, có móc trống | 40 |
| 4 áo, 3 móc | 81 | 0 | 36, có móc chung | 45 |
| 4 áo, 4 móc | 256 | 24 | **0** | 232 |

Với ba áo và ba móc thì không ai làm được. Nếu không có móc chung, ba chiếc áo dùng ba cái móc khác nhau, nên không còn móc nào trống. Nếu có móc chung, ba chiếc áo dùng nhiều nhất là hai móc, nên phải có một móc trống. Vậy hai lỗi cùng đến hoặc cùng vắng mặt. Điều này đúng mỗi khi số áo bằng số móc và số ấy hữu hạn. Thêm một cái móc hoặc một chiếc áo thì ông Loxenn được toại nguyện, nhưng khi ấy lại không thể có một buổi tối không lỗi nào.

### 2. Những hạt đậu biết đường về

Bạn cần chừng ba mươi hạt đậu khô. Đặt bốn hạt lên bàn. Quy tắc thứ nhất bảo: nhân đôi. Quy tắc thứ hai bảo: thêm ba hạt. Hãy làm quy tắc này rồi đến quy tắc kia. Trước khi đếm, hãy nói xem đổi thứ tự thì kết quả có khác không.

![Hình 1. Bốn hạt đậu đi qua hai quy tắc, theo thứ tự này và theo thứ tự kia.](figs/02-vi.svg)

| Số đậu lúc đầu | 0 | 1 | 4 | 10 |
|---|---:|---:|---:|---:|
| Nhân đôi trước, thêm ba sau | 3 | 5 | 11 | 23 |
| Thêm ba trước, nhân đôi sau | 6 | 8 | 14 | 26 |

Hàng thứ hai luôn nhiều hơn 3 hạt, vì ở đó ba hạt thêm vào cũng được nhân đôi: $2(n+3)=2n+6$, còn thứ tự kia cho $2n+3$.

Bây giờ hãy nhờ ai đó lấy một số đậu bí mật, nhân đôi, thêm ba rồi cho bạn biết kết quả. Từ 17, bạn đi ngược lại thế này: bớt ba, còn 14, rồi chia đôi, còn 7. Bước làm sau cùng được gỡ ra trước tiên.

Còn nếu người ấy bảo là 8? Vậy thì có ai đó đếm nhầm. Bớt ba thì còn 5 hạt, không chia đôi thành số hạt nguyên được. Với quy tắc đi từ số đậu đến số đậu này, 8 là một cái móc trống.

### 3. Lần gieo sau cuốn sách

Bạn cần hai con xúc xắc, một đỏ, một xanh, và một người bạn cầm cuốn sách to. Người bạn gieo cả hai con sau cuốn sách rồi chỉ nói cho bạn biết tổng. Bạn phải nói mỗi con ra mấy chấm. Bạn sẽ đúng bao nhiêu lần?

Quy tắc ở đây đưa mỗi cặp, chẳng hạn (đỏ 2, xanh 5), đến tổng của cặp ấy. Có $6\cdot6=36$ cặp mà chỉ có 11 tổng, từ 2 đến 12. Vậy phải có những cặp chung một tổng.

![Hình 2. Tất cả 36 kết quả gieo và tổng của chúng. Những kết quả có tổng 7 nằm trên một đường chéo.](figs/03-vi.svg)

| Tổng | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Số kết quả cho tổng ấy | 1 | 2 | 3 | 4 | 5 | 6 | 5 | 4 | 3 | 2 | 1 |

Hàng thứ hai cho biết tạo ảnh của mỗi tổng có bao nhiêu kết quả. Chỉ với 2 và 12 thì bạn chắc chắn được. Với mỗi tổng khác, bạn có thể chọn sẵn một kết quả và lần nào cũng nói kết quả ấy. Đó là một nửa đường về: tổng trong câu trả lời của bạn luôn đúng, còn số chấm trên từng con thì chỉ thỉnh thoảng mới đúng. Danh sách của bạn khi ấy có 11 kết quả, mỗi tổng một kết quả. Bạn đúng khi hai con xúc xắc ra một kết quả có trong danh sách, tức là 11 trong 36 kết quả.

Hai con xúc xắc này còn cho thấy vì sao phải cẩn thận với chữ "và" khi lấy ảnh. Nếu con đỏ ra 1 thì tổng nằm từ 2 đến 7. Nếu con xanh ra 1 thì tổng cũng nằm từ 2 đến 7. Cả sáu tổng đều có trong hai danh sách. Nhưng nếu con đỏ **và** con xanh cùng ra 1 thì chỉ còn tổng 2.

## Câu đố


1. Quy tắc nào dưới đây là hàm? (a) Mỗi người ứng với số tuổi tròn của mình. (b) Mỗi cuốn sách ứng với tác giả của nó. (c) Mỗi số thực ứng với một số có bình phương bằng số ấy.
2. Các áo A, B, C, D, E treo ở các móc 2, 4, 2, 1, 4, và có bốn cái móc. Tìm ảnh của $\{A,C\}$, tạo ảnh của $\{1,4\}$ và tạo ảnh của $\{3\}$.
3. Cho $f(x)=x^2+1$ và $g(x)=3x-2$. Tính $(g\circ f)(2)$ và $(f\circ g)(2)$, rồi tìm công thức cho mỗi hàm hợp.
4. Đơn ánh, toàn ánh, cả hai hay không phải cái nào? Ở đây $\mathbb N$ gồm các số 0, 1, 2 và cứ thế mãi, còn $\mathbb Z$ gồm mọi số nguyên, kể cả số âm. (a) $n\mapsto3n$ từ $\mathbb N$ đến $\mathbb N$. (b) $n\mapsto n+7$ từ $\mathbb Z$ đến $\mathbb Z$. (c) $(a,b)\mapsto a+b$ từ các cặp số nguyên đến $\mathbb Z$.
5. Có bao nhiêu hàm từ $\{1,2,3\}$ đến $\{a,b\}$? Trong đó bao nhiêu hàm là toàn ánh, bao nhiêu hàm là đơn ánh?
6. Oliver khẳng định: "Nếu $f$ là đơn ánh thì $g\circ f$ là đơn ánh." Chứng minh của cậu có ba dòng. (i) Lấy $a$ và $a'$ khác nhau. (ii) Khi đó $f(a)$ và $f(a')$ khác nhau. (iii) Khi đó $g(f(a))$ và $g(f(a'))$ khác nhau. Dòng nào sai? Hãy cho một phản ví dụ.
7. Cho $f(x)=\dfrac{x+1}{x-1}$ với mọi số thực $x\neq1$. Vì sao $f(x)$ không bao giờ bằng 1? Vậy có thể coi $f$ là hàm từ tập các số thực khác 1 đến chính tập ấy. Tính $f(f(x))$. Hàm ngược của $f$ là gì?
8. Khách nhận vé, vé ứng với móc, và rốt cuộc không có hai vị khách nào chung móc. Có chắc là không hai khách nào chung vé không? Có chắc là không hai vé nào chung móc không?
9. Với hai con xúc xắc, ảnh của phần chung nhỏ hơn phần chung của hai ảnh. Hãy chứng minh: nếu $f$ là đơn ánh thì $f(S\cap S')=f(S)\cap f(S')$ với mọi tập hợp $S$ và $S'$. Hãy chứng minh thêm rằng nếu $f$ không phải là đơn ánh thì đẳng thức ấy sai với một cặp tập hợp nào đó.

**Gợi ý.** Câu 6: với mỗi dòng, hãy hỏi dòng ấy dùng điều gì. Câu 7: thay $x$ bằng $\frac{x+1}{x-1}$, rồi tính riêng tử số và mẫu số. Câu 8: vẽ hai vị khách và ba tấm vé. Câu 9: lấy một $b$ thuộc cả hai ảnh và hỏi nó từ đâu đến.

::: {.answers}
**Lời giải.**

1. (a) là hàm: ở mỗi thời điểm, mỗi người có đúng một số tuổi. (b) không phải, vì có sách hai tác giả, và có sách không đề tên ai. (c) không phải: số 4 có hai câu trả lời là 2 và $-2$, còn $-1$ thì không có câu trả lời nào là số thực.
2. Ảnh của $\{A,C\}$ là $\{2\}$. Tạo ảnh của $\{1,4\}$ là $\{B,D,E\}$. Tạo ảnh của $\{3\}$ là tập rỗng.
3. $g(f(2))=g(5)=13$ và $f(g(2))=f(4)=17$. Hai công thức là $3(x^2+1)-2=3x^2+1$ và $(3x-2)^2+1=9x^2-12x+5$.
4. (a) Là đơn ánh, vì $3a=3b$ cho $a=b$. Không phải là toàn ánh, vì hàm không nhận giá trị 1. (b) Cả hai: từ $a+7=b+7$ suy ra $a=b$, và $b$ là giá trị tại $b-7$. (c) Là toàn ánh, vì $b=0+b$. Không phải là đơn ánh, vì $(0,1)$ và $(1,0)$ có cùng tổng.
5. Có $2^3=8$ hàm. Hai trong số đó đưa mọi thứ đến cùng một chữ, nên có 6 toàn ánh. Không có đơn ánh nào, theo nguyên lý Dirichlet: ba đồ vật mà chỉ có hai ngăn kéo.
6. Dòng (iii) sai. Dòng ấy dùng đến việc $g$ là đơn ánh, mà chưa ai nói thế. Nếu $f(x)=x$ và $g(x)=0$ trên các số thực thì $f$ là đơn ánh, nhưng $g\circ f$ đưa mọi số đến 0.
7. Nếu $\frac{x+1}{x-1}=1$ thì $x+1=x-1$, tức là $1=-1$, và điều này sai. Với câu thứ hai, tử số là $\frac{x+1}{x-1}+1=\frac{2x}{x-1}$ và mẫu số là $\frac{x+1}{x-1}-1=\frac{2}{x-1}$. Thương của chúng là $x$. Vậy $f(f(x))=x$, và $f$ là hàm ngược của chính mình.
8. Câu đầu: chắc, vì hai vị khách chung vé thì cũng chung móc. Câu sau: không chắc, hai vé có thể chung một móc nếu một trong hai vé ấy chưa hề được phát.
9. Ảnh của phần chung luôn nằm trong cả hai ảnh. Bây giờ lấy $b$ thuộc cả $f(S)$ và $f(S')$. Khi đó $b=f(s)$ với $s\in S$ và $b=f(s')$ với $s'\in S'$. Nếu $f$ là đơn ánh thì $s=s'$, nên phần tử này thuộc cả hai tập hợp, và $b$ thuộc $f(S\cap S')$. Nếu $f$ không phải là đơn ánh thì có $a\neq a'$ với $f(a)=f(a')$. Lấy $S=\{a\}$ và $S'=\{a'\}$. Phần chung của chúng rỗng, còn hai ảnh thì bằng nhau và không rỗng.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Hàm là gì? (5.1) | Mỗi phần tử của tập xác định có đúng một giá trị trong tập đích | Hai phần tử được phép chung một giá trị |
| Mũi tên đi đến những đâu, và xuất phát từ đâu? (5.2) | Ảnh $f(S)$ và tạo ảnh $f^{-1}(T)$ | Với chữ "và", tạo ảnh không gây rắc rối. Ảnh của phần chung thì có thể nhỏ hơn phần chung của hai ảnh |
| Hai quy tắc nối nhau thế nào? (5.3) | $(g\circ f)(x)=g(f(x))$, làm $f$ trước | Đổi thứ tự thì được quy tắc khác, hoặc không được gì |
| Có móc chung không, có móc trống không? (5.4) | Đơn ánh: không có móc chung. Toàn ánh: không có móc trống | Câu trả lời tùy vào tập xác định và tập đích |
| Khi nào đi ngược lại được? (5.5) | Đúng khi $f$ là song ánh | Móc chung làm mất tên chủ áo, móc trống thì không có câu trả lời |
| Một hàng không có điểm cuối là gì? (5.6) | Là một dãy, một hàm trên $\mathbb N$ | Dãy còn nhớ thứ tự, tập giá trị thì không |
| Ai kiểm tra chứng minh? (5.7) | Một chương trình kiểm tra được từng bước | Chương trình không biết ta định nói gì |

::: {.verse}
**Điều thanh treo biết**

| Áo nào cũng một móc treo,
| hàm sau nối bước, đi theo hàm đầu.
| Móc chung, biết áo ai đâu,
| móc còn để trống, hỏi lâu cũng hoài.
|
| Không chung, không trống, cả hai,
| gỡ từ bước cuối, chẳng ai lạc đường.
:::

## Cánh cửa tiếp theo

Mười một giờ, chiếc áo cuối cùng đã theo chủ về nhà. Trên thanh treo ngắn cạnh cửa chỉ còn một chiếc màu đỏ sẫm, thủng túi trái. Đó là chiếc áo ông Loxenn vẫn treo lên mỗi khi chỉ còn thừa đúng một cái móc, để thanh treo khỏi giống cái miệng thiếu một chiếc răng. Ông mặc áo vào. Rồi ông đứng một lúc trước cái móc.

Oliver hiểu ra. Cậu lấy bản danh sách của cả tuần, bảy trang với mọi quy tắc và mọi dấu tích, rồi treo lên đó.

Trên đường ra, ông Loxenn chào bác gác cổng, chào hai ca sĩ và giáo sư Abel. Ông quen nửa thành phố, và nửa thành phố quen ông. Alice muốn ghi cả điều này thành một quy tắc, nhưng không ghi được. Cái móc nối một chiếc áo với một con số. Còn ông Loxenn thì nối với bốn trăm người, trong họ lại có những người nối với nhau, và ai thì ít ra cũng quen chính mình.

![Hình 3. Bên trái, mỗi chiếc áo có một cái móc. Bên phải, có những người quen nhau, và ai cũng quen chính mình.](figs/04-vi.svg)

Đó không phải là hàm, vậy mà vẫn vẽ được bằng mũi tên. Một vật có thể nối với nhiều vật, với chẳng vật nào, hay với chính mình: cái đó gọi là gì?
