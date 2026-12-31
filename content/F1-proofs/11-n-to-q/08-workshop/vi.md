---
title: Cái lán có tường bằng giấy
form: 2
quote: "Thích gì thì cứ mang về, miễn là nói được thứ ấy làm bằng gì. Trừ bánh quy."
by: "Tờ giấy dán trên cửa lán"
---

Cái lán của bà đốc công nằm giữa nhà số $4$ và nhà số $5$. Tường lán dán kín giấy kẻ ô, vì bà thích đứng mà tính. Thứ Hai này, cửa mở cho tất cả mọi người. Bác đưa thư ghé vào xem, ông soát vé mang theo cái kìm bấm lỗ, còn Euclid nằm trong xe cút kít. Trên bàn có mấy lọ mứt đựng đậu khô, một chồng giấy mới và một đĩa bánh quy.

Oliver đi thẳng tới bức tường. Cậu chép lại chỗ đã dừng hôm Chủ nhật, $0{,}142857142857$, rồi tính tiếp. Tường thì dài, nhưng không dài đến thế.

## Phòng thí nghiệm

### 1. Các số dư đi dạo

Muốn chia $1$ cho $7$, ta đổi số $1$ thành mười phần mười. $10$ chia $7$ được $1$, dư $3$. Vậy ta viết chữ số $1$ rồi tính tiếp với số dư $3$. Số $3$ thành $30$, mà $30$ chia $7$ được $4$, dư $2$. Thế là được chữ số $4$ và số dư $2$.

Cô bé Alice nhận ra rằng để tìm chữ số tiếp theo thì chỉ cần số dư. Những gì xảy ra trước đó có thể quên hết. Cô bèn vẽ cho mỗi số dư có thể gặp một ngôi nhà, từ $0$ đến $6$, rồi bảo Oliver đi. Cậu xuất phát ở nhà số $1$. Ở mỗi nhà, cậu làm một bước của phép chia: đọc to một chữ số, rồi sang nhà mang số dư mới.

*Cậu đọc được bao nhiêu chữ số thì tới một ngôi nhà đã từng qua? Hay chẳng bao giờ có chuyện ấy? Bạn hãy đoán trước.*

::: {.play #remainder-walk}
![Hình 1. Bảy số dư của phép chia cho 7. Đường đi bắt đầu ở nhà số 1.](figs/01-vi.svg)

Trên giấy: hãy vẽ bảy ngôi nhà. Ở nhà số $r$, tính $10\cdot r$, chia cho $7$, đọc chữ số, rồi sang nhà mang số dư. Ở nhà số $1$ ta có $10=1\cdot7+3$, nên bạn đọc "một" rồi sang nhà số $3$. Sau đó hãy chia cho $8$, với tám ngôi nhà, và chia cho $12$, với mười hai ngôi nhà.
:::

Các số khác làm gì thì xem sau thí nghiệm thứ ba, để bạn được tự đi trước.

### 2. Cái cốc tự trả nợ

Bạn cần một cái cốc, mười một hạt đậu đen và mười một hạt đậu trắng. Lúc đầu, bỏ vào cốc chín hạt đen và năm hạt trắng. Mỗi hạt đen là một con cá đang có, mỗi hạt trắng là một con cá đang nợ. Vậy cái cốc là một trang trong cuốn sổ nợ, *có 9, nợ 5*. Nhắm mắt lại, lấy ra hai hạt. Nếu hai hạt khác màu, bỏ cả hai ra đĩa, vì một con cá đang có trả được một con cá đang nợ. Nếu hai hạt cùng màu, bỏ cả hai trở lại cốc. Lắc đều, và cứ thế cho đến khi trong cốc chỉ còn một màu, hoặc không còn hạt nào. Cuối cùng sẽ còn lại gì? Hãy bảo mọi người quanh bàn cùng đoán, rồi làm ba lần. Sau đó thử với hai cốc còn lại trong bảng.

![Hình 2. Một lần lấy từ cốc. Hai hạt khác màu cùng ra đi, hai hạt cùng màu thì trở lại.](figs/02-vi.svg)

| Trong cốc | Đen | Trắng | Cuối cùng còn gì |
|---|---:|---:|---|
| cốc thứ nhất | $9$ | $5$ | $4$ hạt đen |
| cốc thứ hai | $2$ | $6$ | $4$ hạt trắng |
| đổ chung hai cốc | $11$ | $11$ | không còn gì |

Mỗi lần đậu ra theo một thứ tự khác, mà kết cục bao giờ cũng vậy. Bớt đi một hạt đen và một hạt trắng là đi từ trang $(9,5)$ sang $(8,4)$, rồi sang $(7,3)$, và tiếp nữa. Mấy trang ấy đều là cùng một tài khoản. Ta dừng lại khi hoặc hết nợ, hoặc hết cá, và với tài khoản này thì đó là trang $(4,0)$. Vậy mỗi con số của hôm thứ Tư, kể cả món nợ, đều có một trang ngắn nhất, và cái cốc tìm ra trang ấy. Ngăn kéo ở ô cửa nhỏ cũng giữ cho mỗi giá một tấm vé theo đúng kiểu này.

Còn hàng cuối? Thừa $4$ con cá với thiếu $4$ con cá thì thành $0$. Cái cốc vừa làm phép cộng.

### 3. Một tờ giấy cho đường chéo

Lấy hai tờ giấy A4. Đặt tờ thứ nhất xuống rồi gấp sao cho cạnh ngắn nằm khít lên cạnh dài. Nếp gấp là đường chéo của một hình vuông có cạnh bằng cạnh ngắn. Bây giờ đặt cạnh dài của tờ thứ hai dọc theo nếp gấp. Bạn thấy gì?

![Hình 3. Nếp gấp trên tờ thứ nhất là đường chéo của một hình vuông. Cạnh dài của tờ thứ hai nằm dọc theo nếp gấp ấy.](figs/03-vi.svg)

Mắt nhìn thì thấy khít. Tờ giấy dài $297$ mi-li-mét, rộng $210$ mi-li-mét, nên cạnh dài bằng $\frac{297}{210}=\frac{99}{70}$ cạnh ngắn. Hôm thứ Sáu, đường chéo ấy là chỗ bánh xe kêu. Vậy một tờ giấy đã lấp được khe hở rồi sao?

| Phân số | Bình phương của tử số | Hai lần bình phương của mẫu số |
|---|---:|---:|
| $\frac75$ | $7\cdot7=49$ | $2\cdot5\cdot5=50$ |
| $\frac{99}{70}$ | $99\cdot99=9801$ | $2\cdot70\cdot70=9800$ |

Chưa. Ở một hàng thì thiếu một, ở hàng kia thì thừa một. Nếp gấp dài chừng $296{,}98$ mi-li-mét, và không mắt nào thấy nổi một chỗ lệch chưa tới một phần năm mươi mi-li-mét. Nhân tiện, từ $\frac75$ lăn một lần là tới $\frac{99}{70}$: số đi cặp là $\frac{10}7$, và số chính giữa $\frac{49}{35}$ và $\frac{50}{35}$ là $\frac{99}{70}$.

Người làm giấy không chọn con số này để chiều lòng đường sắt. Họ muốn nửa tờ giấy có cùng hình dạng với cả tờ. Nếu cạnh dài là $a$ và cạnh ngắn là $b$, thì nửa tờ có hai cạnh là $b$ và $\frac a2$. Cùng hình dạng nghĩa là $\frac ab=b:\frac a2=\frac{2b}a$, suy ra $a\cdot a=2\cdot b\cdot b$. Không có hai số nguyên mi-li-mét nào làm được thế. Một nửa của $297$ là $148{,}5$, và ngoài tiệm, nửa tờ ấy, tức là tờ A5, rộng $148$.

### Lời đáp của thí nghiệm thứ nhất

![Hình 4. Ba đường đi của các số dư. Đường thứ nhất là một vòng tròn, đường thứ hai dừng ở nhà số 0, đường thứ ba là một thòng lọng.](figs/04-vi.svg)

| Phân số | Đường đi | Các chữ số |
|---|---|---|
| $\frac17$ | $1,3,2,6,4,5$ rồi về $1$ | $142857$, lặp đi lặp lại |
| $\frac18$ | $1,2,4,0$ | $125$, sau đó chỉ có $0$ |
| $\frac1{12}$ | $1,10,4$ rồi lại $4$ | $083$, sau đó chỉ có $3$ |
| $\frac1{13}$ (không có trong hình) | $1,10,9,12,3,4$ rồi về $1$ | $076923$, lặp đi lặp lại |

Sau sáu chữ số, Oliver đã về lại nhà số $1$. Từ cùng một nhà thì đường đi tiếp cũng y như trước, nên các chữ số lặp lại, và cậu có thể đặt bút xuống. Với $7$ thì chỉ có bảy ngôi nhà. Sau nhiều nhất bảy bước, thế nào cậu cũng tới một nhà đã từng qua. Có $12$ ngôi nhà, hay một triệu ngôi nhà, thì cũng vậy. Thế nên các chữ số của một phân số hoặc dừng lại, hoặc từ một chỗ nào đó cứ lặp mãi một cụm. Trường hợp đầu gọi là **số thập phân hữu hạn**, trường hợp sau gọi là **số thập phân vô hạn tuần hoàn**.

Bà đốc công nhướng một bên mày nhìn Hình 4. Kia là vòng tròn và thòng lọng, những con phố hỏng mà bà đã cấm một tuần trước. Các con số thì không ở được trên phố ấy, nhưng các số dư ngày nào cũng đi trên đó.

## Câu đố

Bốn câu đầu hợp để nghĩ trên đường về nhà. Với câu 5, hãy nghĩ tới phân số tối giản. Với câu 6, hãy tính với hai giá vé đã cho trước, rồi mới tính bằng chữ. Với câu 7, hãy so số ấy với một trăm lần của nó. Ba câu cuối khó nhất, được phép lấy thêm một cái bánh quy.

1. Bác thợ sơn vừa gắn biển mới cho con phố: $5$, $8$, $11$, $14$, $17$ và tiếp nữa. Biển đầu tiên là $5$, và "kế tiếp" nghĩa là thêm ba. Trên con phố này, hai dòng của phép cộng được dựng lại, với chính những tấm biển ấy làm số. $11$ cộng $11$ là bao nhiêu?
2. Hãy dựng "gấp đôi" từ "kế tiếp" bằng hai dòng, không dùng phép cộng. Rồi tính gấp đôi của $3$ từng bước một.
3. Những trang nào sau đây là cùng một tài khoản? $(3,8)$, $(7,2)$, $(0,5)$, $(6,11)$, $(5,0)$.
4. Có hai quy tắc cho một trang $(a,b)$. Quy tắc A: nhân $a$ với $b$. Quy tắc B: lấy số lớn trừ số nhỏ. Quy tắc nào trả lời về *tài khoản*, dù người ta chìa ra trang nào?
5. Ngăn kéo của ô cửa nhỏ giữ gì cho $\frac05$, và giữ gì cho $\frac{-6}{-9}$?
6. Cách cộng giá vé của Oliver, tử cộng tử, mẫu cộng mẫu, không cho ra tổng. Nhưng hãy thử với $\frac35$ và $\frac23$. Kết quả nằm ở đâu? Chứng minh rằng lần nào cũng thế, nếu cả hai giá có mẫu số lớn hơn $0$ và giá thứ nhất là giá nhỏ hơn.
7. $0{,}272727\ldots$ là phân số nào?
8. Với những số $q$ nào từ $2$ đến $12$ thì các chữ số của $\frac1q$ dừng lại?
9. Có phân số nào có bình phương bằng $8$ không? Hãy dùng điều bạn đã biết từ hôm thứ Sáu.
10. Hãy nhìn $0{,}101001000100001\ldots$, trong đó sau mỗi chữ số $1$, số chữ số $0$ lại tăng thêm một. Đó có phải là một phân số không?

::: {.answers}
**Lời giải.**

1. $17$. Biển $11$ treo trên ngôi nhà mà từ nhà đầu tiên đi hai bước thì tới. Vậy "cộng $11$" nghĩa là đi tiếp hai bước, và từ $11$ đi hai bước thì tới $17$. Biển đầu tiên, $5$, bây giờ làm việc mà trước kia số $0$ làm.
2. Viết $d(n)$ cho gấp đôi của $n$. Hai dòng là $d(0)=0$ và $d(s(n))=s(s(d(n)))$. Vậy $d(1)=2$, $d(2)=4$ và $d(3)=6$.
3. $(3,8)$, $(0,5)$ và $(6,11)$ là món nợ $5$, vì $3+5=8+0$ và $0+11=5+6$. $(7,2)$ và $(5,0)$ là số $5$, vì $7+0=2+5$.
4. Chỉ có quy tắc B. Quy tắc A cho $10$ với $(2,5)$ và cho $18$ với $(3,6)$, mà đó là cùng một tài khoản. Với quy tắc B, một trang khác của tài khoản ấy có cả hai chỗ cùng nhiều hơn, hoặc cùng ít hơn, đúng một lượng như nhau, nên hiệu vẫn giữ nguyên.
5. Với $\frac05$, ngăn kéo giữ $0$ và $1$, vì $0$ và $5$ đều chia hết cho $5$. Với $\frac{-6}{-9}$ thì giữ $2$ và $3$.
6. Ta được $\frac58$, và $\frac35<\frac58<\frac23$, vì $3\cdot8=24$ nhỏ hơn $5\cdot5=25$, còn $5\cdot3=15$ nhỏ hơn $8\cdot2=16$. Trường hợp chung: giả sử $\frac ab<\frac cd$, tức là $ad<bc$. Khi đó $a(b+d)=ab+ad$ nhỏ hơn $ab+bc=b(a+c)$, nên kết quả lớn hơn $\frac ab$. Tương tự, $(a+c)d=ad+cd$ nhỏ hơn $bc+cd=(b+d)c$, nên kết quả nhỏ hơn $\frac cd$.
7. Gọi số ấy là $x$. Khi đó $100x=27{,}2727\ldots=27+x$. Vậy $99x=27$, và $x=\frac{27}{99}=\frac3{11}$. Cũng như hôm thứ Bảy, ở đây ta tạm tin rằng một dãy chữ số không dứt là một số và nhân với $100$ được theo cách ấy.
8. Với $2,4,5,8,10$. Các chữ số dừng lại nếu $q$ là ước của một trong các số $10,100,1000$ và tiếp nữa. Chẳng hạn $1000=125\cdot8$, nên $\frac18=\frac{125}{1000}=0{,}125$. Ngược lại, nếu các chữ số dừng, chẳng hạn sau ba chữ số, thì $\frac1q=\frac k{1000}$ với $k$ là số nguyên. Vậy $1000=k\cdot q$, và $q$ là ước của một số như thế. Các số còn lại, $3,6,7,9,11,12$, không là ước của lũy thừa nào của $10$, vì mỗi số ấy đều có một ước nguyên tố khác $2$ và $5$.
9. Không. Nếu $q\cdot q=8$ thì $\frac q2\cdot\frac q2=\frac84=2$. Mà không phân số nào có bình phương bằng $2$.
10. Không. Nếu đó là một phân số thì các chữ số phải dừng lại, hoặc từ một chỗ nào đó phải lặp lại một cụm. Chúng không dừng, vì lúc nào cũng còn một chữ số $1$ nữa. Còn nếu có một cụm lặp lại, ta đi đủ xa để gặp một hàng số $0$ dài hơn hai lần cụm ấy. Trong hàng này có trọn một cụm, nên cụm ấy toàn số $0$, và sau đó không thể có chữ số $1$ nào nữa. (Nhãn thứ hai của hôm thứ Bảy cũng không cứu được. Những nhãn ấy kết thúc bằng toàn số $9$, mà thế cũng là lặp lại.)
:::

## Sổ tay của cả chương

| Câu hỏi | Chương này trả lời | Khi nào phải cẩn thận |
|---|---|---|
| Số tự nhiên làm bằng gì? | Một chiếc hộp rỗng và bước "kế tiếp" | Ba quy tắc cấm vòng tròn, thòng lọng và dãy nhà phía sau |
| Phép cộng làm bằng gì? | Hai dòng: không bước nào, và thêm một bước | Điều $m+n=n+m$ phải được chứng minh. Một quy tắc trông rất giống phép cộng lại không có điều ấy |
| Số nhỏ hơn $0$ là gì? | Một lớp các trang *có a, nợ b* | Câu hỏi dành cho cả lớp thì không được phụ thuộc vào trang được chìa ra |
| Phân số là gì? | Một lớp các tấm vé *a đồng cho b trẻ em* | Mẫu số không bao giờ là $0$ |
| Các phân số có đủ làm một đường thẳng không? | Không. Ở chỗ có bình phương bằng $2$, bánh xe kêu | Giữa hai phân số khác nhau luôn còn một phân số nữa, mà khe hở vẫn không khép lại |
| Làm sao nói được là còn thiếu gì? | Đặt một cận trên nhỏ nhất cho mỗi đống khác rỗng và có cận trên | Trong chương này chưa ai làm ra sợi dây |
| Tiếng "được" ở ô cửa nhỏ đáng giá gì? | Chứng minh khớp với khẳng định trên giấy | Người thư ký không biết mình định nói gì |

::: {.verse}
**Thành phố làm bằng gì**

| Chỉ là chiếc hộp rỗng thôi,
| Thêm câu "kế tiếp", phố rồi mọc lên.
| Nợ thì viết mấy trang liền,
| Vé thì bao tấm, giá tiền như nhau.
|
| Chìa ra tờ trước, tờ sau,
| Tính ra đáp số có đâu đổi dời.
| Ray kê phân số đầy rồi,
| Vẫn kêu một tiếng ở nơi không ngờ.
:::

Buổi chiều, bà đốc công gỡ tấm biển xuống. NƠI ĐÂY SẼ MỌC LÊN THÀNH PHỐ CỦA NHỮNG CON SỐ không còn đúng nữa, vì thành phố đã mọc lên rồi. Oliver xin tấm biển mang về, và bà hỏi tấm biển làm bằng gì. Lần này cậu biết. Tấm biển làm bằng gỗ, và mặt sau vẫn còn trống.

## Cánh cửa tiếp theo

Cậu cắp tấm biển đi dọc con phố, qua tiệm cá, qua bến xe điện, tới tận cuối thanh ray. Sau thanh tà vẹt cuối cùng có một cánh cổng mà hai bạn chưa thấy bao giờ. Cổng cũ lắm, cũ hơn cả thành phố, và có ai đã viết phấn kín từ trên xuống dưới: dòng nọ dưới dòng kia, toàn ký hiệu nhỏ, và dưới cùng là một ô vuông vẽ ngay ngắn.

Alice đọc dòng đầu. *Không phân số nào có bình phương bằng 2.* Chính vì câu này mà hôm thứ Sáu bánh xe đã kêu.

![Hình 5. Cánh cổng cuối cùng sau thanh ray, với một chứng minh viết bằng phấn cũ. Có những dòng gần như không đọc được nữa.](figs/05-vi.svg)

"May mà người ta đã chứng minh rồi," Oliver nói. Cô gật đầu, nhưng mắt không rời cánh cổng. Cả thành phố dựa trên các chứng minh. Hôm Chủ nhật, người thư ký ở ô cửa nhỏ đã đọc vài chứng minh từng dòng một, nhưng ông chỉ đọc những gì viết bằng thứ tiếng của ông. Chứng minh này viết bằng phấn, viết cho người đọc. Cô đặt ngón tay lên một dòng ở giữa, và đầu ngón tay dính một vệt trắng. Đã có ai đọc hết từ dòng đầu đến dòng cuối chưa? Và một người kiểm tra chứng minh của người khác bằng cách nào?
