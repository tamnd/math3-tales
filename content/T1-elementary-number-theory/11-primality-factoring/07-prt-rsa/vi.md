---
title: Vì sao chiếc hộp vẫn đóng
form: 2
quote: "Ổ khóa tốt là thứ tôi có thể vừa uống trà vừa giảng cho kẻ trộm nghe. Thường thì họ xin về sớm."
by: "Bác gác cửa, tay rót chén thứ hai"
---

Cả đêm qua họ chỉ mải nhìn con số trên nắp. Bây giờ Alice mới thấy mặt trước chiếc hộp sắt có dán một tờ hướng dẫn sử dụng. Hướng dẫn rất ngắn. "Viết thư của bạn thành một số nhỏ hơn số của tôi. Nâng lên lũy thừa $65537$. Bỏ số dư vào khe. Ai cũng được làm việc này."

Oliver cho là cẩu thả. Ai cũng biết cách khóa thì ai cũng biết cách mở. Cửa nhà cậu là thế. Vặn chìa sang phải thì đóng, vặn sang trái thì mở.

Bác gác cửa mang ra bốn chén trà và ngồi xuống cùng. Bác nói: "Cả đêm qua các vị đã ngắm sản phẩm tốt nhất của xưởng. Tôi sẽ giảng cho mà nghe, kể cả những chỗ bí mật. Nghe xong cũng không mở được đâu."

Làm sao một quy tắc mà ai cũng biết, còn đường quay về thì chỉ một người biết?

![Hình 1. Chiếc hộp. Con số trên nắp chạy ba vòng quanh mép. Ai cũng khóa được một lá thư bằng con số ấy, nhưng chỉ một người mở được.](figs/01-vi.svg)

## Một chiếc hộp nhỏ để nhìn vào trong

Có một chiếc hộp nhỏ để tập, mang số $33$. Hướng dẫn ghi: nâng lên lũy thừa $3$. Thư của Alice là số $7$. Cô bé tính $7^3=343=10\cdot33+13$, vậy cô bỏ số $13$ vào khe.

Từ $13$ làm sao về lại $7$? Cô xem chuyến đi với bước "nhân $7$" trên bàn $33$ chỗ. Sau một bước, chuyến đi tới $7$, chính là lá thư. Sau ba bước thì tới $13$. Đi tiếp sẽ gặp $25$, $10$, $4$, và đến bước thứ mười thì tới $1$. Bước thứ mười một lại là số $7$.

![Hình 2. Chuyến đi "nhân 7" trên bàn 33 chỗ. Sau 3 bước lá thư bị khóa, sau 21 bước nó lại mở ra.](figs/02-vi.svg)

Vậy chủ nhân chiếc hộp cũng đi tới. Người ấy cứ đi tiếp cho hết vòng, rồi lá thư lại hiện ra! Người ấy nâng $13$ lên lũy thừa $7$. Tới số $13$ là đã đi ba bước, bảy lần ba bước là $21$ bước, tức là hai vòng trọn và thêm một bước. $13^7$ dư $7$. Thư đã mở.

Nhưng sao người ấy biết số mũ đúng là $7$, khi chưa hề nhìn thấy lá thư? Vì $33=3\cdot11$. Ở bàn ẩn $3$ chỗ, cứ $2$ bước là hết vòng, ở bàn $11$ chỗ thì $10$ bước, như Fermat nói. Sau $2\cdot10=20$ bước, chuyến đi ở cả hai bàn đều đã về tới $1$, nên ở bàn lớn cũng vậy, **bất kể lá thư là số nào**. Với số $7$ thì mới $10$ bước đã về tới nơi, và $20$ bước là hai vòng như thế. Mà $3\cdot7=21$ hơn $20$ đúng một. Nếu ở một bàn ẩn lá thư tình cờ đứng ở số $0$ thì nó cứ ở yên đó, nên bên ấy cũng không có gì sai.

## Vẫn thế, với số lớn hơn

Chiếc hộp tiếp theo mang số $3233$ và số mũ $17$. Alice muốn gửi số $65$. Chiếc máy bên trái bình phương bốn lần rồi nhân thêm một lần với $65$.

| Số mũ | 1 | 2 | 4 | 8 | 16 | 17 |
|---|---:|---:|---:|---:|---:|---:|
| Số dư modulo $3233$ | 65 | 992 | 1232 | 1547 | 789 | **2790** |

Cô bỏ $2790$ vào khe. Ai muốn mở thì cần một số $d$ sao cho $17\cdot d$ bước là vừa trọn các vòng và thêm một bước. Chủ nhân biết $3233=61\cdot53$. Vậy cứ $60\cdot52=3120$ bước là hết vòng. Để tìm $d$, người ấy chia lấy dư như khi tìm ước chung lớn nhất, rồi đi ngược lại từng dòng. Đây là một cách làm có từ lâu, xem ở phần bí mật toán học. Kết quả là $d=2753$, và số này đúng, vì

$$17\cdot2753=46\,801=15\cdot3120+1$$

Và $2790^{2753}$ dư $65$. Đó là cách làm việc của **RSA**, đặt theo tên Ron Rivest, Adi Shamir và Leonard Adleman. Cặp số $3233$ và $17$ là **khóa công khai**, ghi ngay trên hộp. Số $2753$ là **khóa riêng**. Chìa khóa thường ngày là một miếng kim loại dùng cho cả hai việc. Ở đây có hai con số, và cầm số dùng để khóa thì không mở được.

Oliver hỏi sao cậu không tự tính lấy $2753$. Cậu biết $17$. Cậu cũng biết $3233$. Cậu chỉ thiếu số $3120$, mà muốn có nó thì phải có $61$ và $53$. Với $3233$, việc ấy mất vài phút. Với $617$ chữ số, cậu lại đứng đúng chỗ đã đứng suốt đêm qua: trước một tích số mà chưa ai tách nổi.

![Hình 3. Từ lá thư đến số đã khóa thì ai cũng đi được. Đi tiếp để mở thì phải có hai số nguyên tố.](figs/03-vi.svg)

## Oliver làm ổ khóa

Đến trưa, Oliver đã tự làm được một ổ khóa. Cậu lấy trên kệ hai số nguyên tố $1009$ và $1013$, số nào cũng có huy hiệu và chứng minh đàng hoàng, rồi đóng tích của chúng lên khóa: $1\,022\,117$. Cậu chọn hai số ở cạnh nhau vì nghĩ hàng xóm thì gắn bó hơn.

Alice nhìn con số, lát đúng một hình vuông gạch, rồi trả cậu cả hai số nguyên tố. $1011^2$ thừa $4$, mà $4$ là số chính phương. Vậy $1\,022\,117=(1011-2)(1011+2)$. Dấu đóng trên ổ khóa còn chưa kịp nguội.

::: {.verse}
**Hai số láng giềng**

| Hai anh sát vách kề vai,
|     Tưởng đâu gắn bó cả hai một nhà.
| Hình vuông thừa bốn gạch hoa,
|     Cả hai lộ mặt bước ra chịu hàng.
| Khóa bền chớ chọn cùng làng,
|     Tung đồng xu chọn, mỗi chàng một nơi.
:::

Giờ thì đã rõ vì sao đêm qua dài đến thế. Xưởng khóa biết những viên gạch của Alice, biết chữ "có lẽ", biết cả hai đôi giày. Họ làm ổ khóa sao cho cách nào cũng kẹt.

| Điều làm khóa bật mở | Ổ khóa mắc phải | Xưởng tránh bằng cách nào |
|---|---|---|
| Hai số nguyên tố gần nhau | $1\,022\,117=1009\cdot1013$ | bốc cả hai ngẫu nhiên, hầu như không bao giờ chúng ở gần nhau |
| $p-1$ chỉ gồm số nguyên tố nhỏ | $2\,021\,027=1009\cdot2003$, vì $5040$ chia hết cho $1008$ | số nguyên tố lớn bốc ngẫu nhiên hiếm khi như vậy |
| Có một số nguyên tố nhỏ | lại $2\,021\,027$, $45$ lượt | cả hai số đều dài hơn $300$ chữ số |
| Hai ổ khóa chung một số nguyên tố | $3233$ và $4087$ | mỗi ổ khóa bốc số mới |

Dòng cuối là dòng đáng bực nhất. Ở đó chẳng ai phải phân tích số nào. $\gcd(3233,4087)=61$ là cả hai cùng mở, bằng một phép tính mà Euclid cũng làm được.

![Hình 4. Hai chiếc hộp có chung một số nguyên tố thì làm lộ lẫn nhau.](figs/04-vi.svg)

Thế còn cánh cửa cũ? Bác gác cửa bảo đó là sản phẩm đầu tay của xưởng, làm từ thời chữ số còn đắt.

## Dễ ở một chiều

Muốn làm một ổ khóa, xưởng cần hai số nguyên tố dài hơn $300$ chữ số. Lấy chúng ở đâu ra? Bốc ngẫu nhiên một số lẻ rồi đưa tới cửa sổ. Ở cỡ này, khoảng $355$ số lẻ thì có một số nguyên tố. Bác gác cửa hỏi từng số, và hầu hết đều trượt ngay câu đầu. Máy tính làm việc đó trong chốc lát.

Vậy mọi điều họ học được từ buổi tối đầu tiên đều nằm trong chiếc hộp này. Lũy thừa thì rẻ, dù số mũ có khổng lồ. Một số có nguyên tố hay không thì biết được nhanh, mà không cần tìm ra ước nào. Nhân hai số nguyên tố với nhau thì viết một dòng là xong. Nhưng từ tích mà tìm lại hai số ấy thì, theo những gì người ta biết, tốn công đến mức chưa ai làm nổi với một số như số trên hộp.

![Hình 5. Ba việc với các số nguyên tố dài hơn 300 chữ số. Chỉ có việc cuối là chậm.](figs/05-vi.svg)

"Theo những gì người ta biết", mấy chữ ấy nghe thì nhẹ mà nghĩa thì nặng. Chưa ai chứng minh được rằng không có cách nhanh. Ta chỉ có kinh nghiệm: nhiều người giỏi đã tìm, tìm rất lâu. Số lớn nhất thuộc loại này mà chúng tôi đọc tin là đã có người phân tích được dài $250$ chữ số. Việc đó xong vào tháng 2 năm 2020, tốn $2700$ năm tính toán nếu chỉ dùng một nhân của bộ xử lý. Tất nhiên người ta đã dùng nhiều nhân cùng lúc.

Lại còn một loại máy làm được việc đó, chỉ có điều chưa đủ lớn. Năm 1994, Peter Shor tìm ra một phương pháp cho máy tính lượng tử, tìm rất nhanh độ dài của một vòng, và từ đó ra hai phần. Máy tính lượng tử thì người ta đã làm ra rồi. Nhưng tính đến cuối năm 2026, chúng tôi chưa đọc thấy chiếc nào đủ lớn cho một chiếc hộp như thế. Nhưng các xưởng đã bắt đầu thay khóa. Tháng 8 năm 2024, cơ quan tiêu chuẩn của Mỹ công bố một quy tắc trao đổi khóa mới, tên là ML-KEM. Quy tắc này không dùng tích của các số nguyên tố nữa.

## Con đường đã đi

![Hình 6. Từ giá của một phép nhân đến ổ khóa mà ai cũng đóng được.](figs/06-vi.svg)

::: {.verse}
**Hướng dẫn sử dụng**

| Cứ đi, chớ có quay về,
|     Trọn vòng, thêm bước, thư kề bên ta.
| Lời ghi chẳng giấu người xa,
|     Khóa thì dễ đấy, mở ra khó lòng.
| Có hai số giấu bên trong,
|     Ai tìm ra được là xong, mở liền.
:::

Chiều tối, Alice viết một lá thư cho chủ nhân chiếc hộp, dù chẳng biết đó là ai. Cô cảm ơn vì ổ khóa tốt. Cô đổi thư thành các con số, nâng từng số lên lũy thừa $65537$ rồi đẩy tờ giấy qua khe. Nó rơi êm xuống những tờ giấy khác. Ở phía bên này đồi, không ai đổi nó lại thành thư được nữa, kể cả Alice.

Ra tới bậc thềm, cô dừng lại. Ai cũng bỏ thư vào hộp ấy được. Vậy làm sao chủ nhân biết thư này là của cô? Cô đã quên ký tên, mà cô cũng không biết ký lên một con số thì ký thế nào.

## Bí mật toán học

> **Khóa RSA:** cho $p\ne q$ là hai số nguyên tố, $n=pq$, và cho $e$, $d$ là hai số nguyên dương thỏa mãn $ed\equiv1\pmod{(p-1)(q-1)}$. Khi đó $(n,e)$ là khóa công khai, $d$ là khóa riêng.
>
> **Khóa và mở:** một lá thư là một số $m$ với $0\le m<n$. Khóa lại, ta được $c\equiv m^e\pmod n$, và mở ra bằng $c^d\equiv m\pmod n$. Điều này đúng với mọi $m$ như thế.
>
> **Độ an toàn:** ai biết $p$ và $q$ thì tính được $d$. Nếu hai số nguyên tố lớn và được bốc ngẫu nhiên thì với máy tính ngày nay chưa ai biết cách nào nhanh để tìm $p$ và $q$ từ $n$. Cũng chưa ai chứng minh được rằng không có cách như vậy.

Cách đọc các ký hiệu: $n$ là số ghi trên hộp, $e$ là số mũ để khóa, $d$ là số mũ để mở. Trong sách, khóa thư gọi là **mã hóa**, mở thư gọi là **giải mã**, còn khóa riêng cũng gọi là **khóa bí mật**.

Chủ nhân tìm $d$ bằng cách nào? Lấy $17$ và $3120$ rồi chia lấy dư như Euclid: $3120=183\cdot17+9$, rồi $17=9+8$, rồi $9=8+1$. Bây giờ đi ngược lại từng dòng. $1=9-8=9-(17-9)=2\cdot9-17$, mà $9=3120-183\cdot17$ nên $1=2\cdot3120-367\cdot17$. Vậy $17$ nhân $-367$ dư $1$ modulo $3120$, mà trên bàn $3120$ chỗ thì $-367$ và $3120-367=2753$ là cùng một chỗ.

Vì sao ta nhận lại đúng $m$? Viết $ed=1+k(p-1)(q-1)$. Nếu $m$ không chia hết cho $p$ thì $m^{p-1}\equiv1\pmod p$, nên $m^{ed}=m\cdot(m^{p-1})^{k(q-1)}\equiv m\pmod p$. Nếu $m$ chia hết cho $p$ thì hai vế đều là $0$ modulo $p$. Với $q$ cũng thế. Vậy $m^{ed}-m$ chia hết cho cả $p$ lẫn $q$, và vì đó là hai số nguyên tố khác nhau nên nó cũng chia hết cho $n$.

Kèm theo đó là một lời dặn. Thứ ta vừa xem mới là ổ khóa trần. Nếu có người đoán thư của bạn là "có" hoặc "không", họ chỉ việc tự khóa cả hai rồi so. Vì thế các chương trình thật đều trộn số ngẫu nhiên vào từng lá thư trước khi khóa, theo những quy tắc cố định, và ta đừng nên tự viết một chương trình như vậy để dùng thật.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| RSA | Đi tiếp cho hết vòng rồi thêm một bước | Khóa bằng một quy tắc ai cũng được biết |
| Khóa công khai và khóa riêng | Tờ giấy dán trên hộp và con số trong đầu chủ nhân | Nhận thư của những người chưa từng gặp |
| Khóa yếu | Hai nhà láng giềng sát vách | Biết không nên chọn số nguyên tố thế nào |
| Số nguyên tố chung | Hai chiếc hộp làm lộ lẫn nhau | Kiểm tra khóa bằng một ước chung lớn nhất |
| Chiều đi dễ, chiều về khó | Nhân mất một phút, tách ra thì dài hơn một đời người | Hiểu độ an toàn dựa vào đâu, và biết rằng điều đó chưa được chứng minh |

## Thử nghĩ xem

1. Một chiếc hộp mang số $55=5\cdot11$ và số mũ $3$. Số mũ nào mở được nó?
2. Có người gửi lá thư $3$ vào chiếc hộp nhỏ mang số $33$. Số này có ước chung với $33$. Liệu mở ra có đúng không, và vì sao?
3. Nếu xưởng chiều khách, in lên hộp không chỉ $n$ mà cả $(p-1)(q-1)$, thì chuyện gì xảy ra?

::: {.answers}
**Lời giải.** 1. Cứ $4\cdot10=40$ bước là hết vòng. Ta tìm $3d$ hơn một bội của $40$ đúng một: $3\cdot27=81=2\cdot40+1$. Vậy chẳng hạn $d=27$ mở được. Đó không phải là số duy nhất: số $7$ cũng mở được hộp này, vì mới $20$ bước mọi chuyến đi đã về tới $1$, mà $3\cdot7=20+1$. 2. Vẫn đúng. $3^3=27$, và $27^7$ dư $3$. Ở bàn ẩn $3$ chỗ, lá thư đứng ở số $0$ và ở yên đó, còn ở bàn $11$ chỗ thì quy tắc Fermat vẫn dùng được như thường. 3. Khi đó ai cũng tính được $d$ y như chủ nhân, và chiếc hộp mở toang cho mọi người. Người ta còn tìm ra cả hai số nguyên tố: $(p-1)(q-1)=n-(p+q)+1$ cho ta tổng $p+q$, mà biết tổng và tích thì tìm được hai số.
:::

## Ghi chú lịch sử

**Ba tỉ tám trăm triệu năm.** Rivest, Shamir và Adleman gửi bài báo của họ đi vào tháng 4 năm 1977. Trong bài có một bảng cho biết phân tích một số thì mất bao lâu, bằng cách tốt nhất họ biết khi ấy, mỗi bước một phần triệu giây. Với $200$ chữ số, bảng ghi $3{,}8\cdot10^9$ năm, và đó là độ dài họ khuyên dùng. Tháng 2 năm 2020, một số dài $250$ chữ số đã bị phân tích, nhờ nhiều máy tính và một phương pháp tốt hơn. Các tác giả đã viết thẳng rằng họ không có chứng minh cho ổ khóa của mình, chỉ có kinh nghiệm lâu dài của những người đi trước. Đến nay vẫn vậy, và vì thế con số trên hộp ngày nay dài hơn.

*Nguồn: R. L. Rivest, A. Shamir và L. Adleman, "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems". P. W. Shor, "Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer" (bản đầu năm 1994). Thông báo "Factorization of RSA-250" ngày 28 tháng 2 năm 2020. NIST, FIPS 203, ngày 13 tháng 8 năm 2024.*
