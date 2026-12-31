---
title: Hai con xúc xắc, một tích
form: 2
quote: "Tôi kéo tay nắm có bốn lần mà quên mất vì sao mình giận. Yêu cầu trả lại cơn giận cho tôi."
by: "Bác thợ làm bánh, trong sổ góp ý của kho lưu trữ"
---

Trong thị trấn chưa ai từng nhìn thấy hai con xúc xắc. Chúng nằm bên trong cánh tủ, sau một tấm sắt, và người ta chỉ biết đến chúng qua mặt đồng hồ. Kéo tay nắm một cái, hai con xúc xắc lăn, kim chỉ vào tổng của chúng, và nếu tổng là $7$ thì tủ mở. Ai cũng cho rằng đó là hai con xúc xắc thường, có các số từ $1$ đến $6$.

Hôm thứ Ba, Alice muốn biết trong tủ có gì. Cô kéo, kim chỉ số $4$. Cô kéo lần nữa, kim chỉ số $9$. Ông giữ kho ghi cả hai tổng vào một cuốn sổ dày, như ông vẫn ghi mọi lần kéo từ bao năm nay.

Mỗi tổng phải ra chừng bao nhiêu lần? Từ tối hôm trước, ông giữ kho đã có móc áo cho một con xúc xắc. Bây giờ có phải lập một bảng mới cho tổng, dò từng tấm thẻ một, hay ta có thể làm ra móc áo của tổng từ móc áo của hai con xúc xắc?

![Hình 1. Chiếc tủ sau lần kéo đầu tiên của Alice. Hai con xúc xắc ở sau tấm sắt, chỉ có tổng của chúng là nhìn thấy được.](figs/01-vi.svg)

## Oliver cộng hai chiếc móc áo

Con xúc xắc thường có sáu số, mỗi số có xác suất $\frac16$. Trên móc áo, số của mấu là số mũ của $s$, còn tấm thẻ đứng trước nó (truyện 9.1). Vậy móc áo của một con xúc xắc là

$$D(s)=\tfrac16\left(s+s^2+s^3+s^4+s^5+s^6\right)$$

Mặt đồng hồ cộng hai số, thế là Oliver cộng hai móc áo. Cậu lấy dây buộc chúng vào nhau, mấu nào khớp mấu ấy. Giờ đây trên mỗi mấu từ $1$ đến $6$ đều treo $\frac16+\frac16=\frac13$.

Ông giữ kho đi quanh chiếc móc áo kép một vòng. Mọi tấm thẻ gộp lại thành $2$, tức là chắc những hai trăm phần trăm. Mà mấu số $7$ thì không có, nên chiếc tủ sẽ đóng im suốt đời. Oliver đã cộng các xác suất. Mặt đồng hồ thì cộng các số trên xúc xắc, và đó là chuyện khác.

## Hai ngày bỏ quên ô

Ta xét một trường hợp nhỏ hơn đã. Ông giữ kho đếm số ô người ta bỏ quên. Với một ngày, ta đã biết các xác suất: $0{,}2$ cho không chiếc nào, $0{,}4$ cho một chiếc, $0{,}1$ cho hai chiếc và $0{,}3$ cho ba chiếc. Tối nào ông cũng cho người mang ô trả về tận nhà. Gọi $X$ là số ô của thứ Hai và $Y$ là số ô của thứ Ba. Xác suất để hai ngày cộng lại được ba chiếc là bao nhiêu?

Có bốn cách: $0+3$, $1+2$, $2+1$ và $3+0$. Ta giả thiết hai ngày độc lập với nhau: dù nghe tin gì về thứ Hai, các xác suất của thứ Ba vẫn y nguyên. Khi ấy xác suất của một cặp là tích của hai xác suất (chương 2), chẳng hạn cặp $0+3$ có $0{,}2\cdot0{,}3=0{,}06$. Cả bốn cặp gộp lại cho

$$0{,}06+0{,}04+0{,}04+0{,}06=0{,}20$$

Có tất cả mười sáu cặp, và đây là đủ mặt:

| Thứ Hai, rồi thứ Ba | 0 (0,2) | 1 (0,4) | 2 (0,1) | 3 (0,3) |
|---|---:|---:|---:|---:|
| **0** (0,2) | 0,04 | 0,08 | 0,02 | 0,06 |
| **1** (0,4) | 0,08 | 0,16 | 0,04 | 0,12 |
| **2** (0,1) | 0,02 | 0,04 | 0,01 | 0,03 |
| **3** (0,3) | 0,06 | 0,12 | 0,03 | 0,09 |

Các cặp có cùng tổng nằm trên một đường chéo. Ở chương 7 ta đã cộng hai ngọn gió theo lối này. Với mỗi đường chéo, ta nhân từng cặp rồi cộng lại. Công việc ấy có tên là **tích chập**. Cách làm đúng, có điều ở đây phải làm bảy lần, cho các tổng từ $0$ đến $6$.

![Hình 2. Mười sáu cặp. Mỗi đường chéo là một tổng, đường màu cam có tổng bằng 3.](figs/02-vi.svg)

## Mấu tự xếp chỗ cho ta

Bây giờ hãy nhìn hai tấm thẻ cùng với mấu của chúng. Một chiếc ô hôm thứ Hai là $0{,}4\,s$. Hai chiếc ô hôm thứ Ba là $0{,}1\,s^2$. Nhân hai cái với nhau:

$$0{,}4\,s\cdot0{,}1\,s^2=0{,}04\,s^3$$

Đứng trước là $0{,}04$, xác suất của cặp. Trên số mũ là $1+2=3$, tổng của cặp. Xác suất thì nhân, số mũ thì cộng.

Khi nhân cả hai móc áo, mỗi tấm thẻ của chiếc này gặp mỗi tấm thẻ của chiếc kia. Như vậy có mười sáu tích, mỗi tích ứng với một chỗ trong bảng. Các số hạng cùng số mũ được gộp lại, nên cặp nào cũng tự tìm đến mấu mang tổng của mình:

$$\begin{aligned}G(s)\cdot G(s)&=0{,}04+0{,}16\,s+0{,}20\,s^2+0{,}20\,s^3\\&\quad+0{,}25\,s^4+0{,}06\,s^5+0{,}09\,s^6\end{aligned}$$

Ở mấu $3$ treo đúng số $0{,}20$ của ta, và sáu tổng còn lại cũng ra theo.

Quy tắc của truyện này là đây. **Nếu hai biến đếm độc lập thì hàm sinh xác suất của tổng bằng tích hai hàm sinh xác suất của chúng:**

$$G_{X+Y}(s)=G_X(s)\cdot G_Y(s)$$

![Hình 3. Vào hai chiếc móc áo, ra một chiếc. Các tấm thẻ là xác suất của cả hai ngày gộp lại.](figs/03-vi.svg)

Thử lại tại $s=1$ cũng khớp. Giá trị là $1\cdot1=1$. Độ dốc thì tính theo quy tắc đạo hàm của tích, tức độ dốc nhân giá trị cộng giá trị nhân độ dốc: $1{,}5\cdot1+1\cdot1{,}5=3$. Trung bình một ngày là $1{,}5$ chiếc, nên trung bình hai ngày phải là $3$, và đúng là $3$.

## Mặt đồng hồ phải chỉ thế nào

Với mặt đồng hồ, ta cần $D(s)\cdot D(s)$, tức là $\frac1{36}$ nhân với bình phương của $s+s^2+\dots+s^6$. Alice mượn chiếc máy tính lớn của kho, loại hiện được mười hai chữ số. Cô cho $s=10$. Tổng trong ngoặc khi ấy là $1\,111\,110$. Các chữ số xếp từ mấu $6$ ở bên trái xuống mấu $0$ ở bên phải. Mấu $0$ bỏ trống, nên cô bỏ chữ số $0$ ở cuối rồi bình phương phần còn lại:

$$111\,111^2=12\,345\,654\,321$$

Số cách để ra từng tổng, từ tổng $12$ ở bên trái xuống tổng $2$ ở bên phải, hiện ra ở đó: một, hai, ba, lên đến sáu, rồi lại xuống một. Làm được thế vì ở đây không số nào lớn hơn $9$, nên mỗi số nằm gọn trong một chữ số. Tổng $7$ có sáu cách trên $36$. Đó chính là xác suất $\frac16$ mà ở truyện 9.1 ta tạm tin lời ông giữ kho.

![Hình 4. Phân phối của tổng hai con xúc xắc thường, xếp bằng các khối vuông: mỗi khối là một trong 36 cặp.](figs/04-vi.svg)

Rồi họ mở cuốn sổ. Trong đó có $3600$ lần kéo. So sánh rất nhanh, vì mỗi cách phải hiện ra chừng $100$ lần.

| Tổng | Số cách trên 36 | Dự tính | Trong sổ |
|---:|---:|---:|---:|
| 2 | 1 | 100 | 105 |
| 3 | 2 | 200 | 211 |
| 4 | 3 | 300 | 308 |
| 5 | 4 | 400 | 420 |
| 6 | 5 | 500 | 494 |
| 7 | 6 | 600 | 568 |
| 8 | 5 | 500 | 513 |
| 9 | 4 | 400 | 389 |
| 10 | 3 | 300 | 303 |
| 11 | 2 | 200 | 189 |
| 12 | 1 | 100 | 100 |

Chỗ lệch nhiều nhất là tổng $7$, thiếu $32$ lần. Thế có nhiều không? Số lần ra $7$ tuân theo phân phối nhị thức (chương 5), và độ lệch chuẩn của nó là căn bậc hai của $3600\cdot\frac16\cdot\frac56=500$, tức khoảng $22$. Lệch $32$ là chừng một lần rưỡi con số ấy. Với riêng một tổng, lệch như thế là chuyện thường, mà đây lại là chỗ lệch nhiều nhất trong mười một tổng. Vậy cuốn sổ khớp với hai con xúc xắc thường. Ông giữ kho ghi bên dưới: "Hai con xúc xắc thường. Đã chứng minh." Alice nhìn mấy chữ cuối hồi lâu, nhưng không nói gì.

::: {.verse}
**Bác làm bánh nổi giận**

| Bác làm bánh đến, giận sôi,
| Đòi thư mình viết để ngồi mắng thêm.
| Kim qua số chín, lòng êm,
| Giận vơi một nửa, lại mềm như bông.
| Bảy rồi, tủ mở. Bác trông:
| "Chữ ai mà dữ như giông thế này?"
:::

## Con xúc xắc thứ ba, và cả một tuần

Nếu có ba con xúc xắc thì sao? Ta nhân thêm một lần nữa. Lấy tổng $10$. Con thứ ba ra một số từ $1$ đến $6$, nên hai con đầu phải cho $9$, $8$, $7$, $6$, $5$ hoặc $4$. Số cách có sẵn trong bảng: $4+5+6+5+4+3=27$. Với tổng $9$, hai con đầu phải cho từ $8$ xuống $3$, và ta được $5+6+5+4+3+2=25$. Cả hai đều tính trên $6\cdot6\cdot6=216$. Vậy $10$ ra thường hơn $9$ một chút. Dân chơi xúc xắc đã nhận ra điều này từ lâu, trước khi có ai làm ra móc áo, và ghi chú ở cuối truyện kể họ đã nhờ ai giải thích.

![Hình 5. Ba con xúc xắc thường. Tổng 9 và tổng 10 trông như nhau, nhưng tổng 10 có nhiều hơn hai cách.](figs/05-vi.svg)

Nếu $n$ biến đếm độc lập có cùng một bảng thì các móc áo giống hệt nhau, và tích thành một lũy thừa, $G(s)^n$. Với những chiếc ô trong một tuần, đó là $G(s)^7$. Tại $s=0$ ta đọc được xác suất cả tuần không có chiếc ô nào: $0{,}2^7=0{,}0000128$. Một đồng xu ra mặt ngửa với xác suất $\frac14$ có móc áo $\frac34+\frac14s$, vì nó cho số mặt ngửa là $0$ hoặc $1$. Mười đồng như thế có $\left(\frac34+\frac14s\right)^{10}$, và cả bảng nhị thức của chương 5 nằm trong một dòng ấy.

Bảng không có hàng cuối cũng dùng được. Kho nhận thư trong thị trấn, trung bình $2$ lá mỗi ngày, và thư từ bên kia biển, trung bình $3$ lá mỗi ngày. Giả sử cả hai số đều có phân phối Poisson, phân phối của những chuyện hiếm ở chương 5, và độc lập với nhau. Với kỳ vọng $2$, các tấm thẻ ở mấu $0$, $1$, $2$ và $3$ là $e^{-2}$ nhân lần lượt với $1$, $2$, $\frac{2^2}{2!}$ và $\frac{2^3}{3!}$, rồi cứ thế tiếp. Kèm thừa số của từng mấu, móc áo là

$$e^{-2}\left(1+2s+\frac{(2s)^2}{2!}+\frac{(2s)^3}{3!}+\cdots\right)$$

Trong ngoặc là chuỗi của hàm mũ, $e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots$, với $x=2s$. Vậy móc áo là $e^{-2}\cdot e^{2s}=e^{2(s-1)}$. Tương tự, kỳ vọng $3$ cho $e^{3(s-1)}$. Giờ thì nhân:

$$e^{2(s-1)}\cdot e^{3(s-1)}=e^{5(s-1)}$$

Đây là móc áo của phân phối Poisson với kỳ vọng $5$. Cùng một hàm thì cùng một bảng (truyện 9.1). Vậy tổng số thư cũng có phân phối Poisson.

## Đêm những chiếc ô không về nhà

Ta đã giả thiết một điều: hai ngày độc lập với nhau. Nhiều năm trước, có một tối thứ Hai ông giữ kho ngủ gục trên cuốn sổ, và không chiếc ô nào được đem trả tận nhà. Hôm sau trời ráo, chẳng ai tới. Ông đếm những chiếc ô còn đứng đó, và ghi lại đúng con số hôm trước.

Xét riêng từng ngày thì bảng vẫn y như mọi khi. Nhưng tổng của hai lần ghi bây giờ là hai lần số ô hôm thứ Hai. Hai số nguyên bằng nhau thì không bao giờ cộng lại thành $3$.

| Tổng của hai lần ghi | 0 | 2 | 3 | 6 |
|---|---:|---:|---:|---:|
| Hai ngày độc lập | 0,04 | 0,20 | 0,20 | 0,09 |
| Cùng những chiếc ô, đếm hai lần | 0,2 | 0,4 | 0 | 0,3 |

Bảng trên chỉ kê bốn tổng. Móc áo đầy đủ của tổng này là $0{,}2+0{,}4\,s^2+0{,}1\,s^4+0{,}3\,s^6$, khác với tích ở trên. Kỳ vọng thì cả hai trường hợp đều là $3$, vì kỳ vọng vẫn cộng được khi không độc lập (chương 4). Còn tích thì dựa vào bước ta nhân hai xác suất của một cặp. Ở đâu không được làm bước ấy thì cũng không được nhân hai móc áo.

![Hình 6. Màu xanh: hai ngày độc lập. Màu cam: cùng những chiếc ô, đếm hai lần. Cả hai đều có kỳ vọng 3.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ một cặp thẻ đến móc áo của một tổng.](figs/07-vi.svg)

Xế chiều, kim đồng hồ dừng ở số $7$. Alice mở cánh tủ. Bên trong có ba lá thư giận dữ, một lọ mứt mận, và một cuốn sách có bìa dày như viên gạch. Đó là gia phả nhà Quince. Mỗi đời có một trang, ghi tên những người con mang tiếp họ này. Trang cuối cùng còn để trắng, và giữa các trang có kẹp một mẩu giấy gửi ông giữ kho: "Chúng tôi cần đóng thêm bao nhiêu trang nữa?"

Làm móc áo cho số con của một người nhà Quince thì ông biết. Nhưng liệu lúc nào cũng có trang tiếp theo, hay sẽ có một trang để trắng mãi mãi?

## Bí mật toán học

> Cho $X$ và $Y$ là các biến ngẫu nhiên nhận giá trị $0,1,2,\dots$, và **độc lập** với nhau.
>
> **Quy tắc nhân:** $G_{X+Y}(s)=G_X(s)\,G_Y(s)$ với $|s|\le1$, tức là $s$ nằm từ $-1$ đến $1$. Lý do gói trong một dòng: $s^{X+Y}=s^X\cdot s^Y$, và kỳ vọng của tích các thừa số độc lập bằng tích các kỳ vọng.
>
> **Nhiều số hạng:** nếu $X_1,\dots,X_n$ độc lập và đều có hàm sinh $G$ thì $X_1+\dots+X_n$ có hàm sinh $G(s)^n$.
>
> **Hai họ phân phối:** phân phối nhị thức với $n$ phép thử và xác suất $p$ có hàm sinh $\big(1-p+ps\big)^n$. Phân phối Poisson với kỳ vọng $a$ có hàm sinh $e^{a(s-1)}$, và hai biến Poisson độc lập có kỳ vọng $a$ và $b$ thì có tổng là Poisson với kỳ vọng $a+b$.

Cách đọc các ký hiệu: $X_1,\dots,X_n$ là $n$ biến đếm được đánh số, chẳng hạn số ô từ ngày $1$ đến ngày $n$. Chữ nhỏ dưới $G$ cho biết đó là móc áo của ai. Với một tổng dài còn cần thêm một bước: tổng của các số hạng đầu độc lập với số hạng kế tiếp. Điều này đúng khi cả $n$ biến đếm độc lập với nhau trong toàn thể (chương 7).

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Quy tắc nhân | Vào hai chiếc móc áo, ra một chiếc | Tìm phân phối của một tổng |
| Số mũ cộng lại | Cặp nào cũng tự đến mấu mang tổng của mình | Hiểu vì sao quy tắc đúng |
| Tích chập | Các đường chéo trong hình vuông các cặp | Tính tay một tấm thẻ của tổng |
| Lũy thừa $G^n$ | Những chiếc ô trong một tuần | Cộng nhiều biến đếm độc lập, cùng một bảng |
| Poisson cộng Poisson | Thư trong thị trấn và thư từ bên kia biển | Nhận ra phân phối qua hàm sinh |
| Độc lập | Đêm những chiếc ô không về nhà | Biết khi nào không được nhân |

## Thử nghĩ xem

1. Ba đồng xu cân đối và độc lập. Móc áo của một đồng là $\frac12+\frac12s$. Hãy nhân với móc áo của hai đồng còn lại, $\frac14+\frac24s+\frac14s^2$. Kết quả là gì?
2. Gieo cùng lúc một con xúc xắc bốn mặt, ghi số từ $1$ đến $4$, và một con xúc xắc thường sáu mặt. Trong $24$ cặp có mấy cặp cho tổng $5$, và mấy cặp cho tổng $10$?
3. Có đúng một lá thư. Lá thư ấy từ bên kia biển tới với xác suất $\frac12$, còn không thì từ trong thị trấn. Oliver đếm số thư từ biển ($0$ hoặc $1$), đếm số thư trong thị trấn ($0$ hoặc $1$), rồi nhân hai móc áo. Tích ấy nói gì về trường hợp hai lá thư, và vì sao sai?

::: {.answers}
**Lời giải.** 1. $\frac18+\frac38s+\frac38s^2+\frac18s^3$. Đây là móc áo cho số mặt ngửa của ba đồng xu cân đối. 2. Tổng $5$ có bốn cặp, vì con bốn mặt có thể ra $1$, $2$, $3$ hoặc $4$, và lần nào con kia cũng có số khớp với nó. Tổng $10$ có một cặp, $4+6$. 3. Tích là $\left(\frac12+\frac12s\right)^2$, nên nó cho hai lá thư xác suất $\frac14$. Nhưng chỉ có một lá, và tổng luôn bằng $1$. Hai biến đếm không độc lập: biến này là $1$ thì biến kia là $0$.
:::

## Ghi chú lịch sử

**Chín hay mười.** Dân chơi ba con xúc xắc đã nhận thấy tổng $10$ ra thường hơn tổng $9$, dù mỗi tổng đều ghép được từ ba số theo sáu kiểu, chẳng hạn $1+3+6$. Một người mà Galileo phải vâng lời đã hỏi ông lý do, và ông viết một bài ngắn để trả lời. Ông đếm từng lần gieo chứ không đếm số kiểu: $1+3+6$ có thể ra theo sáu thứ tự, còn $3+3+3$ chỉ có một. Bảng của ông cho $27$ lần gieo ra $10$ và $25$ lần ra $9$, trên tổng số $216$. Đó đúng là hai con số ta gặp với con xúc xắc thứ ba trong truyện.

*Nguồn: Galileo Galilei, "Sopra le scoperte dei dadi", Opere, tập 8, Florence 1898, trang 591 đến 594, theo bản dịch tiếng Anh của Đại học York.*
