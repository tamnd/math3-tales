---
title: Ba mươi và tám
form: 2
quote: "Mua vải, tôi luôn mua dư ra một chút. Như thế khỏi phải biết mình cần bao nhiêu."
by: "Bác thủy thủ, ở tiệm may buồm"
---

Hai cánh buồm cũ của bác thủy thủ hình vuông, cánh lớn mỗi cạnh dài $30$ gang tay, cánh nhỏ mỗi cạnh $8$ gang. Vậy có $30\cdot30+8\cdot8=964$ ô vải, mỗi ô dài một gang và rộng một gang.

Võng của bác thì bao giờ cũng dài bằng cạnh cánh buồm lớn và rộng bằng cạnh cánh buồm nhỏ. Mỗi chiếc tốn $30\cdot8=240$ ô, kèm thêm một miếng vá đúng một ô. Ai từng ngủ trên võng của bác đều biết miếng vá ấy để làm gì. Tất cả là $241$ ô, mà $4\cdot241=964$. Thế là bác được bốn chiếc võng với bốn miếng vá, không thừa chút nào. Thiếu chỗ nào thì bác khâu nối chỗ ấy, nên ta chỉ cần đếm số ô vải.

![Hình 1. Hai cánh buồm, và một chiếc võng với miếng vá. Vải của hai cánh buồm đủ cho đúng bốn bộ như thế.](figs/01-vi.svg)

Chuyện như vậy hiếm khi xảy ra. Gọi cạnh của hai cánh buồm là $a$ và $b$ gang, cả hai là số nguyên. Khi đó có $a^2+b^2$ ô vải, còn một bộ võng, tức là chiếc võng kèm miếng vá, tốn $ab+1$ ô. Lấy số thứ nhất chia cho số thứ hai thì phần nhiều là còn dư. Với $5$ và $3$ thì có $34$ ô vải, mỗi bộ võng tốn $16$ ô, và thừa $2$.

Có một mùa đông dài, bác thủy thủ đã thử mọi cặp buồm có cạnh không quá $120$ gang, tất cả là $7260$ cặp. Chỉ ở sáu cặp $a^2+b^2$ chia hết cho $ab+1$, và đây là danh sách của bác.

| Buồm lớn | Buồm nhỏ | Số ô vải | Võng và miếng vá | Được mấy bộ |
|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | 2 | 1 |
| 8 | 2 | 68 | 17 | 4 |
| 27 | 3 | 738 | 82 | 9 |
| 30 | 8 | 964 | 241 | 4 |
| 64 | 4 | 4112 | 257 | 16 |
| 112 | 30 | $13\,444$ | 3361 | 4 |

Cột cuối chỉ có $1$, $4$, $9$ và $16$. Toàn là số chính phương, dù chẳng ai đòi số chính phương cả. Nếu chia hết thì thương, tức số bộ võng, có phải lúc nào cũng là số chính phương không? Bạn có thể thử lại một hai hàng bằng bút chì. Rồi trước khi đọc tiếp, hãy tìm xem hai cột đầu có theo quy luật nào không.

## Nửa lời giải thích

Oliver tìm ra một quy luật rất nhanh. $8$ là $2\cdot2\cdot2$, $27$ là $3\cdot3\cdot3$, còn $64$ là $4\cdot4\cdot4$. Vậy thử cho cạnh lớn bằng lập phương của cạnh nhỏ, $a=b^3$. Khi ấy số ô vải là $b^6+b^2$, tức là $b^2$ nhân với $b^4+1$. Mà $b^4+1$ chính là chiếc võng kèm miếng vá. Cho nên thương là $b^2$, một số chính phương, và ở đây chuyện ấy không hề tình cờ.

Phép chứng minh này đúng, và nó lo được bốn hàng của danh sách. Nhưng $30$ không phải lập phương của $8$, $112$ cũng không phải lập phương của $30$, mà thương vẫn là số chính phương. Ở hai hàng này, hai con số trông chẳng có liên quan gì với nhau.

Giáo sư thì cho rằng $7260$ cặp là đủ rồi.

"Trong nghề của tôi, người ta dừng ở ba," ông nói, "và gọi đó là kinh nghiệm."

Nhưng đó mới chỉ là những cặp không quá $120$, mà buồm thì còn nhiều cỡ lớn hơn. Ta cần một lý do dùng được cho bất kỳ cặp nào chia hết, khỏi phải lập danh sách. Cách làm ấy có tên là **phương pháp lùi vô hạn**, và để bắt đầu thì chỉ cần hai trong sáu hàng kia.

## Còn ai đứng cạnh số tám được nữa?

Alice gác câu hỏi lớn sang một bên và hỏi một câu nhỏ hơn. Giả sử cánh buồm nhỏ vẫn là $8$ và thương vẫn là $4$. Vậy cánh buồm lớn có thể là bao nhiêu? Ta đã biết một đáp số là $30$. Cô viết $x$ cho cạnh của cánh buồm lớn.

$$x^2+64=4\cdot(8x+1)$$

Bên phải là $32x+4$. Bớt $4$ và bớt $x^2$ ở cả hai bên, ta được $60=32x-x^2$, nghĩa là

$$x\cdot(32-x)=60.$$

Lấy một dải vải dài $32$ gang ra thì thấy ngay. Hãy cắt dải vải làm hai đoạn sao cho tích hai độ dài là $60$. Cắt ở $30$ là được, vì $30\cdot2=60$. Nhưng hai đoạn ấy đổi chỗ cho nhau cũng chẳng sao, vì $2\cdot30$ cũng là $60$. Thế nên nếu $x=30$ đúng thì $x=2$ cũng đúng.

![Hình 2. Dải vải dài 32 gang, cắt thành 30 và 2. Nếu một đoạn hợp với số 8 thì đoạn kia cũng hợp.](figs/02-vi.svg)

Vậy hai cặp $30$, $8$ và $8$, $2$ cho cùng một thương, mà cặp thứ hai lại nhỏ hơn. Ta gọi $2$ là **số kết đôi** của $30$. Hai số cộng lại bằng $32$, tức là $4\cdot8$, nên muốn tìm số kết đôi chỉ cần tính $4\cdot8-30=2$.

## Xuống cầu thang

Việc gì làm được một lần thì cứ thử thêm lần nữa. Giữ số $4$, giữ số $2$, và mời số $8$ ra ngoài. Số kết đôi của $8$ là $4\cdot2-8=0$. Vậy cặp tiếp theo là $2$ và $0$. Nghĩa là có một cánh buồm nhỏ đến mức chẳng còn gì. Bác thủy thủ cũng từng có một cánh buồm như thế, sau một trận bão.

![Hình 3. Cầu thang đi xuống từ 30 và 8. Bậc nào cũng giữ nguyên thương 4. Ở bậc cuối, một cánh buồm có cạnh bằng 0.](figs/03-vi.svg)

Ở bậc cuối này, phép tính rất dễ. Số ô vải là $2^2+0^2$. Chiếc võng có chiều rộng $0$, nên chỉ còn lại miếng vá, và miếng vá là $1$ ô. Thương là $2^2$, nhìn là biết ngay số chính phương. Nhưng bậc nào cũng cho cùng một thương. Vậy ở bậc trên cùng nó cũng đã là số chính phương, chỉ có điều đứng ở đó thì chưa nhìn ra.

::: {.verse}
**Cầu thang của những cánh buồm**

| Bốn và tám vẫn ngồi hoài,
|     Ba mươi bước xuống, số hai bước vào.
| Hai ngồi chưa ấm ghế cao,
|     Tám đi, bỗng số không chào ngoài sân.
|
| Xuống không còn bậc để lần,
|     Ở đây phép tính chỉ cần liếc qua.
| Hai lần hai, bốn thôi mà,
|     Trên cao vẫn bốn, ấy là chính phương.
:::

## Cặp nào cũng vậy

Có phải từ mỗi cặp chia hết đều có cầu thang đi xuống không? Gọi hai cạnh là $a$ và $b$, trong đó $a$ không nhỏ hơn $b$, còn $b$ ít nhất bằng $1$. Gọi thương, tức số bộ võng, là $k$. Đó là một số nguyên, và ta chưa biết nó có phải số chính phương hay không. Vải dùng vừa hết, nên

$$a^2+b^2=k\cdot(ab+1).$$

Bên phải là $kab+k$. Bớt $k$ và bớt $a^2$ ở cả hai bên, ta được $b^2-k=kab-a^2$, nghĩa là

$$a\cdot(kb-a)=b^2-k.$$

Với $k=4$ và $b=8$ thì đây lại chính là dải vải lúc nãy: hai đoạn cộng lại bằng $kb$, nhân với nhau bằng $b^2-k$. Hai đoạn ấy đổi chỗ được cho nhau. Vậy đoạn kia, $c=kb-a$, cũng thỏa mãn đúng phương trình của $a$, tức là $c^2+b^2=k\cdot(cb+1)$. Nó là số kết đôi của $a$, và $b$, $c$ là một cặp mới với cùng số $k$. Nhưng chỉ khi ba điều sau đều ổn thì đây mới là một bước đi xuống.

| Cần kiểm tra | Vì sao đúng |
|---|---|
| $c$ là số nguyên | $c=kb-a$, mà $k$, $b$ và $a$ đều nguyên |
| $c$ không âm | Nếu $c$ bằng $-1$ hoặc nhỏ hơn thì $cb+1$ bằng $0$ hoặc nhỏ hơn. Nhưng $k$ nhân $cb+1$ bằng $c^2+b^2$, và số này lớn hơn $0$ |
| $c$ nhỏ hơn $b$ | $a\cdot c=b^2-k$ nhỏ hơn $b^2$, mà $b^2$ không vượt quá $a\cdot b$ |

![Hình 4. Ba điều cần kiểm tra với 30 và 8. Số kết đôi phải là một trong các số nguyên từ 0 đến 7, và ở đây là số 2.](figs/04-vi.svg)

Vậy từ một cặp ta được một cặp nhỏ hơn, vẫn là những số nguyên từ $0$ trở lên. Nếu $c$ chưa phải là $0$ thì làm lại lần nữa. Số sau bao giờ cũng kém số trước ít nhất $1$. Vậy kể từ $b$ chỉ còn nhiều nhất $b$ bước, và cầu thang phải dừng.

"Bậc cuối cùng bao giờ cũng có người đứng," bác thủy thủ nói. "Trên tàu của tôi, đó là bác đầu bếp."

Nó chỉ có thể dừng ở $0$, vì từ mọi số khác ta vẫn còn bước xuống được. Mà khi đến $0$, cặp số gồm một số $r$ nào đó và $0$, nên $k=r^2$. Hễ chia hết thì thương là số chính phương.

| Trong danh sách | Cầu thang | Thương |
|---|---|---:|
| 27 và 3 | 27; 3; 0 | $3^2$ |
| 64 và 4 | 64; 4; 0 | $4^2$ |
| 30 và 8 | 30; 8; 2; 0 | $2^2$ |
| 112 và 30 | 112; 30; 8; 2; 0 | $2^2$ |

Giờ cũng rõ Oliver đã tìm ra điều gì. Ở những cặp của cậu, chẳng hạn $27$ và $3$, số kết đôi của số lớn là $0$ ngay lập tức.

Lùi vô hạn là như vậy: từ mỗi trường hợp làm ra một trường hợp nhỏ hơn, cho đến khi các số hết chỗ để lùi. Cách này còn được gọi là phương pháp xuống thang. Cái tên "vô hạn" nghe hơi oan, vì cầu thang số nguyên bao giờ cũng dừng. Ta cũng có thể nói theo kiểu của các truyện trước trong chương. Giả sử có một số $k$ không phải số chính phương. Trong mọi cặp buồm cho thương $k$ ấy, ta lấy một cặp mà cánh nhỏ là bé nhất. Cặp ấy có thật, vì trong những số nguyên từ $1$ trở lên thì bao giờ cũng có một số bé nhất. Số kết đôi của nó không thể là $0$, nếu không $k$ đã là số chính phương. Vậy bước xuống lại cho hai cánh buồm hẳn hoi, mà cánh nhỏ còn bé hơn cánh bé nhất. Vô lý.

## Cầu thang không có bậc cuối

Ta đã dùng đến số nguyên ở chỗ nào? Thử cho hai cánh buồm có cạnh $6\frac12$ và $\frac12$ gang. Số vải là $42\frac14+\frac14=42\frac12$ ô, còn chiếc võng kèm miếng vá là $3\frac14+1=4\frac14$ ô. Thương đúng bằng $10$. Không thừa chút vải nào, mà $10$ không phải số chính phương.

Số kết đôi của $6\frac12$ là $10\cdot\frac12-6\frac12=-1\frac12$. Bước này rơi xuống dưới $0$, tức là điều thứ hai trong bảng đã hỏng. Lý do ghi ở đó chỉ dành cho số nguyên, vì với số nguyên thì ngay dưới $0$ là $-1$. Còn ở đây $c\cdot b$ chỉ là $-\frac34$, cộng thêm $1$ thì vẫn dương. Mà dù một cầu thang phân số có ở yên phía trên $0$ thì cũng chưa chắc nó dừng. Ta có thể đi từ $1$ xuống $\frac12$, xuống $\frac14$, xuống $\frac18$, và lúc nào cũng còn một bậc nữa.

![Hình 5. Bên trái, các bậc là số nguyên nên cầu thang phải dừng. Bên phải, bậc sau cao bằng nửa bậc trước, và không có bậc cuối cùng.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Giữ hai trong ba số, tìm số kết đôi, kiểm tra ba điều, rồi đọc kết quả ở bậc cuối.](figs/06-vi.svg)

Hãy nghĩ đến cách này khi đề hỏi về số nguyên, mà cứ có một nghiệm thì làm ra được một nghiệm khác cùng loại. Nếu nghiệm mới luôn nhỏ hơn, ta cứ đi xuống cho đến hết. Ở dưới ấy thì dễ kiểm tra.

Bốn chiếc võng sẽ treo ở bức tường phía sau cột buồm, nơi có ba móc đỏ và ba móc xanh. Oliver căng dây từ mỗi móc đỏ sang một móc xanh để xem treo thế nào cho đẹp, và hai sợi dây cắt nhau. Với những người muốn ngủ thì như vậy không ổn. Chỉ có sáu cách nối ba móc đỏ với ba móc xanh. Liệu có phải lúc nào cũng có một cách không sợi nào cắt sợi nào, và có tìm được cách ấy mà không phải thử cả sáu không?

## Bí mật toán học

> **Điều cần chứng minh.** Cho $a$ và $b$ là hai số nguyên, mỗi số ít nhất bằng $1$. Nếu
>
> $$k=\frac{a^2+b^2}{ab+1}$$
>
> là số nguyên thì $k$ là số chính phương.
>
> **Bước xuống.** Giả sử $a\ge b$. Số kết đôi $c=kb-a$ là số nguyên với $0\le c<b$, và cặp $b$, $c$ cho cùng một số $k$.
>
> **Bậc cuối.** Các số nguyên từ $0$ trở lên không thể giảm mãi. Vậy ta đến một cặp $r$, $0$, và ở đó $k=r^2$.
>
> **Phương pháp lùi vô hạn.** Nếu từ mỗi nghiệm gồm những số nguyên từ $0$ trở lên đều có một nghiệm cùng loại nhỏ hơn, thì không có nghiệm nào cả. Nếu chỉ bước xuống được khi còn ở phía trên $0$, thì nghiệm nào cũng dẫn xuống $0$.

Cách đọc các ký hiệu: $k$ là số bộ võng cắt được. Nói $a$ và $c$ kết đôi với nhau nghĩa là tổng của chúng bằng $kb$ và tích của chúng bằng $b^2-k$. Cả hai đều hợp với $b$, vì $x\cdot(kb-x)$ không thay đổi khi $x$ và $kb-x$ đổi chỗ cho nhau.

## Sổ tay của Alice

| Việc tôi làm | Với hai cánh buồm | Cẩn thận |
|---|---|---|
| Giữ lại vài số và hỏi về số còn lại | Giữ 4 và 8, cho 30 thay đổi | Tìm mọi nghiệm, đừng dừng ở nghiệm đã biết |
| Tìm số kết đôi | Tổng là 32, tích là 60 | Phải cùng loại: nguyên và không âm |
| Chứng tỏ nó nhỏ hơn | $c<b$ | Với phân số thì nhỏ hơn vẫn chưa đủ |
| Đi xuống đến cùng | Ở số 0 thì đọc được số chính phương | Phải nói vì sao không dừng sớm hơn |

## Thử nghĩ xem

1. Hai cánh buồm có cạnh $240$ và $27$ gang cũng chia hết. Chúng cho mấy chiếc võng, và cầu thang gồm những số nào?
2. Hãy dùng cầu thang để đi lên: sau $0$; $2$; $8$; $30$; $112$ là số nào? Quy tắc nào cho ra số ấy?
3. Giả sử $\sqrt2$ bằng một phân số $\frac ab$ với $a$, $b$ là số nguyên ít nhất bằng $1$, và ta lấy phân số có $b$ nhỏ nhất. Hãy kiểm tra rằng $\frac{2b-a}{a-b}$ cũng sẽ bằng $\sqrt2$. Vì sao điều này mâu thuẫn?

::: {.answers}
**Lời giải.** 1. Số ô vải là $57\,600+729=58\,329$, và $240\cdot27+1=6481$. Thương là $9$. Số kết đôi của $240$ là $9\cdot27-240=3$, số kết đôi của $27$ là $9\cdot3-27=0$. Cầu thang là $240$; $27$; $3$; $0$, và $9=3^2$. 2. Tổng của hai số kết đôi bằng $4$ lần số đứng giữa chúng. Vậy số tiếp theo là $4\cdot112-30=418$. 3. Ta có $a^2=2b^2$. Khi đó $(2b-a)^2=4b^2-4ab+a^2=6b^2-4ab$, và $2(a-b)^2=2a^2-4ab+2b^2$ cũng bằng $6b^2-4ab$. Vậy bình phương của phân số mới là $2$, và phân số ấy dương, vì $\sqrt2$ nằm giữa $1$ và $2$, nên $a$ nằm giữa $b$ và $2b$. Cũng vì thế $a-b$ là một số nguyên lớn hơn $0$ và nhỏ hơn $b$. Như vậy lại có một mẫu số nhỏ hơn mẫu số nhỏ nhất.
:::

## Ghi chú lịch sử

**Một bài toán ở Canberra.** Câu hỏi về những chiếc võng là bài thứ sáu của kỳ thi Olympic Toán học Quốc tế năm 1988, tổ chức ở Canberra. Trong đề bài không có mảnh vải nào: cho $a$ và $b$ là hai số nguyên dương sao cho $ab+1$ là ước của $a^2+b^2$, hãy chứng minh rằng $\frac{a^2+b^2}{ab+1}$ là bình phương của một số nguyên. Đó là bài cuối cùng của ngày thi thứ hai. Hai chữ "nguyên" và "dương" trong đề chính là hai điều mà các bước kiểm tra của cầu thang cần đến.

*Nguồn: Olympic Toán học Quốc tế lần thứ 29, Canberra 1988, đề thi ngày thứ hai, imo-official.org, mở ngày 1 tháng 1 năm 2027.*

**Cầu thang bỏ dở của Fermat.** Năm 1659, Pierre de Fermat nhờ Pierre de Carcavi chuyển cho Christiaan Huygens một bản kể về những khám phá của mình trong số học. Ông mô tả ở đó phương pháp lùi vô hạn. Ví dụ của ông là: mỗi số nguyên tố lớn hơn một bội của $4$ đúng một đơn vị đều là tổng của hai số chính phương. Nếu có một số nguyên tố như thế mà không viết được thành tổng hai số chính phương, ông lập luận, thì sẽ có một số nhỏ hơn cũng không viết được, rồi cứ thế mãi. Ông không nói làm sao tìm ra số nhỏ hơn. Về sau Leonhard Euler mới bổ sung những bước còn thiếu.

*Nguồn: J. J. O'Connor và E. F. Robertson, MacTutor History of Mathematics, "Pierre de Fermat", mở ngày 1 tháng 1 năm 2027.*
