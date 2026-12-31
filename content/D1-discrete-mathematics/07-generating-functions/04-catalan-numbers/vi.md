---
title: Áo lồng trong áo
form: 2
quote: "Xin quý vị xem trong bụng áo trước khi kêu mất áo."
by: "Bà thợ giặt trả lời đội hợp xướng của thị trấn"
---

"Đừng treo bên cạnh," bà thợ giặt nói hôm thứ Tư, miệng còn ngậm một chiếc kẹp. "Lồng vào trong ấy."

Bà đang đứng trên gác phơi với đống áo của đội hợp xướng. Áo nào cũng giống áo nào, và sào trên gác thì không đủ chỗ cho ngần ấy chiếc. Bà bèn cài áo này vào trong áo kia. Một chiếc áo chứa được nhiều chiếc khác, xếp thành một hàng trước ngực, và mỗi chiếc trong hàng ấy lại chứa được một hàng của riêng nó.

Oliver đưa bà chiếc tiếp theo và tự hỏi bà có bao nhiêu lựa chọn. Có bao nhiêu cách treo $n$ chiếc áo giống nhau, nếu áo được phép lồng trong áo?

## Ba chiếc áo, năm cách

Trước hết phải nói rõ thế nào là một cách. Áo giống hệt nhau, nên chiếc nào nằm ngoài cũng vậy. Thứ tự từ trái sang phải thì có tính, trên sào cũng như ở trong lòng áo. Áo trống treo bên trái, áo chứa một chiếc khác treo bên phải, đó là một cách. Đổi chỗ hai chiếc ấy thì được cách thứ hai.

Một chiếc áo chỉ có một cách treo. Hai chiếc thì có $2$ cách: treo cạnh nhau, hoặc chiếc này nằm trong chiếc kia. Ba chiếc thì có $5$ cách.

![Hình 1. Năm cách treo ba chiếc áo giống nhau.](figs/01-vi.svg)

Sào để trống là một cách treo $0$ chiếc áo. Bà thợ giặt ghi các con số lên dây phơi như mọi khi: kẹp cho biết số áo, thẻ cho biết số cách.

| Số áo | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Số cách | 1 | 1 | 2 | 5 | ? | ? |

Oliver nhìn các số $1,2,5$ và nghĩ ra quy tắc ngay: lấy số trước nhân ba rồi bớt một. Quả vậy, $3\cdot1-1=2$ và $3\cdot2-1=5$. Thế thì bốn chiếc áo phải có $3\cdot5-1=14$ cách, năm chiếc phải có $3\cdot14-1=41$ cách. Cậu ngồi lên giỏ quần áo và vẽ hết các cách cho bốn chiếc. Được đúng $14$. Rồi cậu bắt đầu vẽ cho năm chiếc, kéo tấm chăn lên quàng vai, và suốt một giờ không ai thấy cậu đâu.

## Chiếc áo đầu hàng

Alice không tin quy tắc ấy. Nó cho ra những con số, nhưng chẳng dính dáng gì đến áo. Cô nhìn một sào đầy áo và tìm xem có thể tách nó ra ở chỗ nào.

Sào nào có áo thì cũng có một chiếc đầu hàng, ở ngoài cùng bên trái. Chiếc áo này chia những chiếc còn lại thành hai nhóm: nhóm nằm trong nó, và nhóm treo bên phải nó. Nhóm bên trong làm thành một hàng, nhóm bên phải cũng làm thành một hàng. Mỗi hàng ấy lại là một sào áo lồng trong áo, chỉ có điều ít áo hơn.

![Hình 2. Chiếc áo đầu hàng chia n chiếc còn lại làm hai. Ở đây k chiếc nằm trong nó, n − k chiếc treo bên phải.](figs/02-vi.svg)

Có bốn chiếc áo thì khi treo chiếc đầu hàng rồi, còn lại ba. Bên trong nó có thể có $0$, $1$, $2$ hoặc $3$ chiếc, những chiếc khác ở bên phải. Mỗi cách lồng bên trong ghép được với mỗi cách treo bên phải, nên ta nhân. Rồi ta cộng bốn trường hợp:

$$1\cdot5+1\cdot2+2\cdot1+5\cdot1=14.$$

![Hình 3. Cả mười bốn cách treo bốn chiếc áo, xếp theo số áo nằm trong chiếc đầu hàng: 5, 2, 2 và 5.](figs/03-vi.svg)

Vậy số $14$ của Oliver là đúng. Với năm chiếc áo thì còn lại bốn, và tổng có năm phần:

| Trong áo đầu hàng | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Bên phải nó | 4 | 3 | 2 | 1 | 0 |
| Số cách | $1\cdot14$ | $1\cdot5$ | $2\cdot2$ | $5\cdot1$ | $14\cdot1$ |

Cộng lại được $14+5+4+5+14=42$, chứ không phải $41$.

Đúng lúc ấy Oliver chui ra từ sau mấy chiếc giỏ, tay cầm bốn mươi mốt bức vẽ. Cậu bảo đã tìm khắp rồi, không còn cách nào nữa. Alice lật từng tờ. Thiếu mất cách mà cả năm chiếc áo lồng hết vào nhau. Giáo sư Abel liền bảo Oliver bỏ tấm chăn ra. Gác lạnh, nên cậu đã mặc năm chiếc áo lồng vào nhau: cách thứ bốn mươi hai ở ngay trên người cậu.

Quy tắc của Oliver khớp được bốn số đầu, nhưng thế chưa chứng tỏ gì. Quy tắc của Alice thì có lý do, vì có bao nhiêu áo cũng tách được ở chiếc đầu hàng. Các số $1,1,2,5,14,42,\dots$ gọi là **số Catalan**, và ta viết $C_n$ cho số cách treo $n$ chiếc áo. Có $n+1$ chiếc thì khi treo chiếc đầu hàng rồi, còn lại $n$ chiếc. Nếu $k$ chiếc nằm bên trong thì $n-k$ chiếc ở bên phải:

$$C_{n+1}=C_0C_n+C_1C_{n-1}+\cdots+C_nC_0.$$

::: {.verse}
**Chiếc áo đầu hàng**

| Mở chiếc áo đầu hàng,
| Xem mấy áo trong lòng.
| Những chiếc còn lại đó
| Bên phải, xếp thành dòng.
|
| Số cách xếp bên trong
| Nhân số cách bên phải.
| Trong chứa từ không chiếc
| Đến tất cả còn lại.
|
| Mỗi trường hợp một tích,
| Cộng hết lại là xong.
| Năm áo: bốn hai cách,
| Khỏi ngồi vẽ lòng vòng.
:::

## Sợi dây nằm trong chính nó

Quy tắc này đòi mọi tấm thẻ đứng trước. Nhưng hãy nhìn vế phải. Trong mỗi số hạng, hai chỉ số nhỏ cộng lại bằng $n$. Đó chính là thẻ ở kẹp số $n$ khi đem sợi dây nhân với chính nó, như hôm thứ Hai.

Gọi $C$ là dây của các số Catalan. Alice nhân nó với chính nó, từng kẹp một: $1$, rồi $1+1=2$, rồi $2+1+2=5$, rồi $5+2+2+5=14$. Thẻ của $C\cdot C$ vẫn là các thẻ của $C$, chỉ thiếu số $1$ đầu tiên. Dời chúng ra xa một kẹp rồi treo lại số $1$ vào kẹp số $0$ thì ta lại có $C$:

$$C=1+x\,C^2.$$

![Hình 4. Dây C, dây C nhân C, rồi chính dây ấy dời đi một kẹp và thêm số 1 ở đầu. Dây cuối cùng lại là C.](figs/04-vi.svg)

Nói thành lời thì đây là điều ta đã biết. Một sào hoặc là trống, đó là số $1$. Hoặc nó có một chiếc áo đầu hàng, đó là $x$, và hai sào nữa, một ở trong, một ở bên phải, đó là $C\cdot C$. Giá $C$ không đứng ở cả hai vế thì viết nhãn cho dây này đã dễ.

## Căn bậc hai của một sợi dây phơi

Ở trường, gặp phương trình có $C$ và $C^2$ thì ta tạo ra một bình phương đủ. Giáo sư cũng làm thế trên mặt sau một tờ hóa đơn. Ông nhân $C=1+xC^2$ với $4x$, chuyển $4xC$ và $4x$ sang vế kia, rồi cộng thêm $1$:

$$\begin{gathered}4xC=4x+4x^2C^2\\1-4xC+4x^2C^2=1-4x.\end{gathered}$$

Vế trái là một bình phương đủ, vì $(1-u)^2=1-2u+u^2$, ở đây $u=2xC$. Vậy dây $D=1-2xC$ có bình phương bằng $1-4x$, và trong bình phương ấy không còn $C$ nữa.

Alice muốn nhìn tận mắt trên các kẹp. Dây $D$ có số $1$ ở kẹp số $0$, sau đó là các số Catalan nhân với $-2$: $1,-2,-2,-4,-10,-28$. Trong $D\cdot D$, kẹp số $1$ có $-2-2=-4$. Kẹp số $2$ có $-2+4-2=0$, kẹp số $3$ có $-4+4+4-4=0$, còn kẹp số $4$ có $-10+8+4+8-10=0$.

![Hình 5. Dây D và bình phương của nó. Từ kẹp số 2 trở đi, thẻ nào của bình phương cũng là 0.](figs/05-vi.svg)

Vậy sợi dây $D$ dài vô tận, nhân với chính nó, cho ra một dây chỉ có hai thẻ. Dây nào có bình phương bằng $1-4x$ thì gọi là **căn bậc hai** của $1-4x$. Nếu thẻ đầu tiên là $1$ thì chỉ có một dây như thế, vì ta tìm được lần lượt từng thẻ. Giả sử đã biết $1$ và $-2$, còn thẻ tiếp theo là $d$. Ở kẹp số $2$ của bình phương, $1\cdot d$, $(-2)\cdot(-2)$ và $d\cdot1$ gặp nhau. Tổng là $2d+4$ và phải bằng $0$, nên $d=-2$. Những thẻ sau cũng thế: thẻ mới góp mặt hai lần, còn mọi thứ khác trên kẹp ấy đều đã biết. Vậy $D=\sqrt{1-4x}$, và từ $D=1-2xC$ ta có cái nhãn của $C$:

$$C=\frac{1-\sqrt{1-4x}}{2x}.$$

Ở đây được phép chia cho $2x$, dù $x$ không có nghịch đảo. Dây $1-D$ có số $0$ ở kẹp số $0$, nên mọi thẻ đều lùi được một kẹp về phía cửa sổ mà không có gì rơi vào bếp.

## Bà thợ giặt đi dọc theo dây

Nhãn có dấu căn thì ngắn đấy, nhưng làm sao đọc từ đó ra tấm thẻ ở kẹp số $10$? Ta có thể điền từng kẹp như vừa rồi, nhưng khi ấy thẻ nào cũng cần đến mọi thẻ đứng trước. Bà thợ giặt có một mẹo làm bằng tay để đi nhanh hơn. Bà đi dọc theo dây, nhân mỗi tấm thẻ với số của kẹp giữ nó, rồi treo nó gần cửa sổ hơn một kẹp. Thẻ ở kẹp số $0$ thành $0$ và được cất đi. Dây mới gọi là **đạo hàm**, viết bằng một nét phẩy nhỏ, $D'$. Ai đã biết từ này qua độ dốc của đường cong thì sẽ gặp lại đúng quy tắc ấy, còn ở đây nó chỉ là một quy tắc cho các tấm thẻ.

Với $D$, các kẹp cho $1\cdot(-2)$, $2\cdot(-2)$, $3\cdot(-4)$, $4\cdot(-10)$, vậy $D'=-2-4x-12x^2-40x^3-\cdots$.

![Hình 6. Mỗi thẻ nhân với số của kẹp rồi lùi một kẹp về phía cửa sổ.](figs/06-vi.svg)

Mẹo này rất hợp với phép nhân. Hai thẻ ở kẹp $i$ và kẹp $j$ gặp nhau ở kẹp $i+j$, nên tích của chúng được nhân với $i+j$, tức là một lần $i$ và một lần $j$. Phần $i$ thuộc về dây thứ nhất, phần $j$ thuộc về dây thứ hai, và ta có quy tắc cho tích

$$(A\cdot B)'=A'\cdot B+A\cdot B'.$$

Bây giờ lấy $D\cdot D=1-4x$ và áp dụng mẹo cho cả hai vế. Vế trái cho $D'D+DD'$, tức là $2D\,D'$. Vế phải cho $-4$. Chia đôi thì được $D\,D'=-2$. Nhân hai vế với $D$ một lần nữa: $D^2D'=-2D$. Mà $D^2$ là $1-4x$, nên

$$(1-4x)\,D'=-2D.$$

Phương trình này đọc được từng kẹp một. Gọi $d_n$ là thẻ của $D$ ở kẹp số $n$, và hãy nhìn kẹp số $4$. Kẹp số $4$ của $D'$ giữ $5d_5$. Kẹp số $4$ của $4xD'$ giữ $4$ lần tấm thẻ mà $D'$ có ở kẹp số $3$, tức là $4\cdot4d_4$. Vậy $5d_5-16d_4=-2d_4$, hay $5d_5=14d_4$. Với $d_4=-10$ ta được $d_5=-28$, đúng như trên dây.

Ở kẹp số $n$, cũng các bước ấy cho $(n+1)d_{n+1}=(4n-2)\,d_n$. Với $n\ge1$ thì $d_{n+1}=-2C_n$ và $d_n=-2C_{n-1}$. Chia cho $-2$ và cho $n+1$, ta có

$$C_n=\frac{4n-2}{n+1}\,C_{n-1}.$$

Bây giờ mỗi thẻ chỉ cần tấm thẻ đứng ngay trước nó. Từ $14$ được $\frac{18}6\cdot14=42$, và từ $42$ được $\frac{22}7\cdot42=132$. Hệ số nhân luôn nhỏ hơn $4$, và càng ra xa càng gần $4$.

Ta còn có thể đi hết các kẹp trong một lần. Hệ số nhân là $\frac{2(2n-1)}{n+1}$. Nhân cả tử lẫn mẫu với $n$ thì nó thành $\frac{2n(2n-1)}{n(n+1)}$. Nhân các phân số này với nhau cho $1,2,\dots,n$ thì trên tử có đủ các số từ $1$ đến $2n$. Dưới mẫu có $n!$ và $(n+1)!$. Vậy

$$C_n=\frac{(2n)!}{n!\,(n+1)!}=\frac1{n+1}\binom{2n}n.$$

Với bốn chiếc áo thì được $\frac15\cdot70=14$, với mười chiếc thì được $\frac1{11}\cdot184\,756=16\,796$.

## Họ hàng của những chiếc áo

Một chiếc áo mở ra rồi khép lại thì giống như một cặp dấu ngoặc. Vậy năm cách treo ba chiếc áo cũng là năm cách viết ba cặp ngoặc: `()()()`, `()(())`, `(())()`, `(()())`, `((()))`. Gặp ngoặc mở thì đi lên, gặp ngoặc đóng thì đi xuống, ta được một con đường qua những ngọn đồi, không bao giờ chui xuống dưới mặt đất. Có những họ hàng khác nhìn không giống lắm, nhưng họ nào cũng tách được ở một chỗ thành hai phần nhỏ hơn cùng loại, và hai phần bất kỳ thì ghép lại được ở một chỗ như thế. Vì vậy quy tắc vẫn là một.

| Ta đếm cái gì | Tách ở đâu |
|---|---|
| Các cách lồng $n$ chiếc áo | Ở chiếc áo đầu hàng |
| Đường đi có $n$ bước lên và $n$ bước xuống, không xuống dưới mặt đất | Ở lần đầu trở về mặt đất |
| Các cách cắt một đa giác $n+2$ đỉnh thành tam giác, theo đường nối các đỉnh | Ở tam giác nằm trên cạnh đáy |
| Các thứ tự thực hiện $n$ phép nhân trong $a_0a_1\cdots a_n$ | Ở phép nhân làm sau cùng |

![Hình 7. Bốn họ với n = 3. Mỗi cột có một thành viên của mỗi họ, tách theo cùng một cách: món tách ra màu xanh dương, phần thứ nhất màu cam, phần thứ hai màu xanh lá.](figs/07-vi.svg)

Họ cuối cùng có ích cho máy tính. Ma trận là một bảng số, và các bảng số cũng nhân được với nhau. Nhân mười bảng theo thứ tự nào trong số ấy cũng ra cùng một tích, nhưng công sức bỏ ra thì khác nhau, và chương trình có $C_9=4862$ thứ tự để chọn.

## Con đường đã đi

![Hình 8. Từ chiếc áo đầu hàng đến công thức.](figs/08-vi.svg)

Đội hợp xướng nhận lại áo trong một gói hàng rất dày. Trên giấy gói, Alice viết:

::: {.verse}
**Căn bậc hai của sợi dây**

| Dây dài khuất nẻo sương mờ,
| Đem nhân với chính nó, giờ còn hai:
| Một, rồi trừ bốn. Ra ngoài
| Kẹp nào cũng chỉ giữ hoài số không.
| Căn dài vào tận mênh mông,
| Bình phương hai thẻ, nằm không hết bàn.
| Áo trong áo, cách muôn vàn,
| Đọc căn thì khỏi vẽ tràn giấy ra.
:::

Cả ngày hôm ấy, thứ tự từ trái sang phải là chuyện quan trọng. Nhưng hôm sau là ngày trả công, mà những đồng xu trong túi thì chẳng có bên trái, cũng chẳng có bên phải. Có bao nhiêu cách trả một hóa đơn, nếu chỉ tính là dùng những đồng xu nào mà không tính thứ tự?

## Bí mật toán học

> **Số Catalan:** $C_0=1$ và $C_{n+1}=C_0C_n+C_1C_{n-1}+\cdots+C_nC_0$. Các số đầu tiên là $1,1,2,5,14,42,132,429,1430$.
>
> **Phương trình của sợi dây:** $C(x)=1+x\,C(x)^2$, vậy $(1-2x\,C(x))^2=1-4x$.
>
> **Đạo hàm của một chuỗi:** với $A(x)=a_0+a_1x+a_2x^2+\cdots$ thì $A'(x)=a_1+2a_2x+3a_3x^2+\cdots$, và $(AB)'=A'B+AB'$.
>
> **Công thức:** $C_n=\dfrac{4n-2}{n+1}\,C_{n-1}$ với $n\ge1$, và $C_n=\dfrac1{n+1}\binom{2n}n=\dfrac{(2n)!}{n!\,(n+1)!}$.

Đọc $C=1+xC^2$ là "hoặc trống, hoặc có một chiếc áo cùng hai sào nhỏ hơn". Một loại đối tượng được đếm bằng số Catalan nếu có đủ ba điều. Có đúng một đối tượng trống. Mỗi đối tượng khác tách được theo đúng một cách thành một món và hai đối tượng nhỏ hơn cùng loại. Và hai đối tượng bất kỳ của loại ấy đều ghép được với nhau như thế. Những hàng áo trống không đạt điều thứ ba: ta tách được chúng ở chiếc đầu hàng, nhưng không được lồng gì vào trong chiếc ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tách ở chiếc áo đầu hàng | Một hàng bên trong, một hàng bên phải | Tìm ra quy tắc |
| $C=1+xC^2$ | Sợi dây nằm trong chính nó | Gói quy tắc thành một phương trình |
| $D=\sqrt{1-4x}$ | Dây vô tận mà bình phương chỉ có hai thẻ | Giải phương trình cho cả một sợi dây |
| Đạo hàm | Thẻ nhân với số của kẹp rồi lùi một kẹp | Biến dấu căn thành một quy tắc ngắn |
| $\frac1{n+1}\binom{2n}n$ | Mười chiếc áo, $16\,796$ cách | Đọc riêng một tấm thẻ |
| Họ hàng | Đồi, đa giác, dấu ngoặc | Nhận ra cùng một quy tắc ở nơi khác |

## Thử nghĩ xem

1. Trong $42$ cách treo năm chiếc áo, có bao nhiêu cách chỉ có một chiếc treo trực tiếp trên sào?
2. Oliver bỏ qua thứ tự từ trái sang phải. Khi ấy có bao nhiêu cách treo ba chiếc áo?
3. Vì sao căn bậc hai của $1-4x$ không thể là một dây có đầu cuối?

::: {.answers}
**Lời giải.** 1. Khi ấy bốn chiếc kia đều nằm trong chiếc đầu hàng, và đó là trường hợp cuối của bảng: $14\cdot1=14$. 2. Bốn cách. Khi ấy áo trống bên trái với áo chứa một chiếc bên phải cũng giống như đổi chỗ hai chiếc ấy cho nhau. 3. Nếu dây kết thúc bằng thẻ $c$ ở kẹp số $m\ge1$ thì bình phương của nó có $c\cdot c$ ở kẹp số $2m$, và số này khác $0$. Nhưng $1-4x$ không có gì sau kẹp số $1$, nên $2m$ phải bằng $1$, điều này không thể có. Còn nếu dây chỉ có một thẻ ở kẹp số $0$ thì bình phương của nó không có gì ở kẹp số $1$.
:::

## Ghi chú lịch sử

**Euler viết thư cho bạn.** Tháng 9 năm 1751, từ Berlin, Leonhard Euler viết cho Christian Goldbach về việc cắt đa giác thành tam giác bằng các đường chéo. Ông đã đếm số cách và đoán ra một công thức. Ông cũng cho biết tổng của chuỗi vô hạn bắt đầu bằng $1+2x+5x^2+14x^3$, trong đó có căn bậc hai của $1-4x$. Ít lâu sau, Johann Segner cũng nghiên cứu những đa giác ấy. Ông tìm ra quy tắc tách đa giác ở một tam giác và dùng nó để lập bảng, nhưng một lỗi tính đã làm sai các số về sau. Bản tóm tắt in kèm bài của ông khen ngợi ông và đưa ra các số đúng. Bản ấy không ký tên, nhưng người viết là Euler.

**Một cái tên đến muộn.** Ở Trung Quốc, Ming Antu gặp chính những con số này vào những năm 1730, khi ông tìm các chuỗi cho hàm sin. Sách của ông mãi đến năm 1839 mới được in, và đến năm 1988 người ta mới nhận ra các con số ấy trong sách. Tên gọi ngày nay lấy từ Eugène Catalan, nhà toán học quê ở Bruges, người viết về chúng năm 1838.

*Nguồn: I. Pak, "History of Catalan numbers", 2014. J. J. O'Connor và E. F. Robertson, "Eugène Charles Catalan", MacTutor History of Mathematics.*
