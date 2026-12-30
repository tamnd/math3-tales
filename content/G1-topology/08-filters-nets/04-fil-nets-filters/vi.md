---
title: Hai giá sách cho một chuyến đi
form: 2
---

Một chuyến đi nặng bốn cân nếu do ông Moore ghi lại, và nặng mười một gam nếu do họa sĩ Victor ghi. Thư viện hội quán có riêng cho mỗi loại một giá. Bên trái đứng những cuốn nhật ký, bên phải nằm những xấp giấy buộc dây.

Đối với bà thư ký hội quán thì như thế là thừa một giá. Muốn biết một hội viên đã tới nơi hay chưa, phải xem cả bên trái lẫn bên phải, và bà sợ có ngày bên trái bảo rồi mà bên phải bảo chưa. Hội viên nào tới nơi thì phải trả chìa khóa, mà chẳng ai trả được nửa chiếc chìa khóa.

Vậy Oliver được giao chép mỗi cuốn nhật ký thành một xấp giấy, còn cô bé Alice thì chép mỗi xấp giấy thành một cuốn nhật ký. Khi ấy chuyến đi nào cũng có mặt trên cả hai giá. Dịch sang rồi dịch về, nó có còn là chuyến đi ấy không?

## Từ nhật ký sang chiếc rây

Có lần ông Moore đi quanh một cái giếng cổ theo đường xoắn ốc. Tối ngày thứ $n$, ông cắm trại cách giếng $\frac1n$ dặm. Oliver lấy một tờ giấy cho trang thứ nhất, đánh dấu lên đó mọi chỗ được ghi kể từ trang $1$. Trên tờ tiếp theo cậu đánh dấu mọi chỗ kể từ trang $2$, và cứ thế đi hết cuốn sách. Một tờ như vậy là một **đuôi** của cuốn nhật ký.

![Hình 1. Những chỗ ông Moore cắm trại quanh giếng. Các miền tô màu chứa đuôi kể từ trang 1, trang 3 và trang 6. Vòng nét đứt có bán kính 1/5 dặm, và cả cái đuôi kể từ trang 6 nằm trong đó.](figs/01-vi.svg)

Các đuôi làm thành một cơ sở bộ lọc. Không đuôi nào trống, vì trang nào cũng có ghi một chỗ. Còn hai đuôi, một kể từ trang $\alpha$, một kể từ trang $\beta$, thì có một trang chung đứng sau, và đuôi kể từ trang này nằm trong cả hai. Vậy chiếc rây của Victor cứ việc giữ mọi tờ chứa một đuôi. Khi nào nó giữ tập $A$? Đúng khi kể từ một trang nào đó, cuốn nhật ký ở hẳn trong $A$.

Cần biết có thế thôi. Nhật ký nói: "Với mọi lân cận của $p$, kể từ một trang nào đó, mọi điểm được ghi đều nằm trong lân cận ấy." Chiếc rây nói: "Lân cận nào của $p$ tôi cũng giữ." Đó là một câu trong hai thứ tiếng. Kể từ trang $6$, ông Moore cắm trại trong vòng bán kính $\frac15$ dặm, nên cái vòng được giữ. Giá bên trái và giá bên phải luôn kể ra những giới hạn như nhau.

## Mười năm, một tờ giấy

Rồi đến một cuốn nhật ký mà ông Moore quý lắm. Suốt mười năm ông đi đi về về giữa lều $0$ và lều $1$, tối nào cũng ghi mình ngủ ở lều nào. Còn hai cuốn nữa cũng thuộc loại này, do các hội viên khác viết.

| Nhật ký | Căn lều mỗi tối | Đuôi nào cũng là | Chiếc rây giữ |
|---|---|---|---|
| của ông Moore | $0,1,0,1,0,1,\ldots$ | $\{0,1\}$ | chỉ $\{0,1\}$ |
| của ông anh họ | $1,0,1,0,1,0,\ldots$ | $\{0,1\}$ | chỉ $\{0,1\}$ |
| của một người lười | $0,0,1,1,0,0,1,1,\ldots$ | $\{0,1\}$ | chỉ $\{0,1\}$ |

(Trong thế giới bé nhỏ này không có chỗ nào khác ngoài hai căn lều.) Ba cuốn nhật ký, một xấp giấy, mà xấp ấy có đúng một tờ. Thứ tự đã mất, và ông ngủ ở lều nào mấy lần cũng chẳng ai biết nữa. Ông Moore lật tờ giấy lại xem, nhưng mặt sau trống trơn.

![Hình 2. Ba cuốn nhật ký. Kể từ trang nào thì về sau cũng gặp đủ hai căn lều, nên cả ba cho cùng một tờ giấy duy nhất.](figs/02-vi.svg)

::: {.verse}
**Mười năm**

| Mười năm đi rồi về,
| Hai căn lều, một lối.
| Viết đầy mười cuốn sổ,
| Nhét căng bao đem tới.
|
| Dốc ra, còn một tờ,
| Cả mười năm gọn lại:
| "Ở đây, hoặc ở kia."
| Ông Moore ngồi ngẩn mãi.
:::

Những gì đã mất không làm hại gì đến giới hạn. Nếu hai căn lều ở cách nhau thì cả ba cuốn đều không có giới hạn, và cả ba có cùng hai điểm tụ. Điểm $p$ là điểm tụ của một cuốn nhật ký nếu sau trang nào cũng còn một trang ghi một điểm nằm trong lân cận của $p$ mà bạn chọn. Nói cách khác, lân cận nào cũng có điểm chung với mọi cái đuôi. Điểm tụ của chiếc rây đúng là như vậy.

## Từ chiếc rây về nhật ký

Phần việc của Alice khó hơn, vì chẳng ai bảo cô phải lấy gì làm số trang. Cô thử một xấp nhỏ trước. Trên ba viên đá $a,b,c$, chiếc rây giữ $\{a,b\}$ và $\{a,b,c\}$. Nó nói: hoặc $a$ hoặc $b$.

"Mỗi tờ một trang," Oliver mách, "trên trang ghi một điểm bất kỳ của tờ ấy." Tờ nhỏ hơn thì đứng sau. Vậy với $\{a,b,c\}$ cô ghi $c$, với $\{a,b\}$ cô ghi $a$, thế là xong cuốn sách. Cô dịch ngược lại ngay cho chắc. Kể từ trang cuối, trong sách chỉ còn $a$. Vậy chiếc rây phải giữ cả $\{a\}$, mà trước đây nó có giữ thế bao giờ. Cuốn nhật ký quả quyết nhiều hơn xấp giấy. Ai chỉ ghi một điểm của mỗi tờ là đã chọn mất rồi, và chọn rồi thì về sau không gỡ ra được.

![Hình 3. Mỗi tờ một điểm. Dịch ngược lại thì được một chiếc rây giữ cả {a} và {a, c}. Nó biết nhiều hơn chiếc ban đầu.](figs/03-vi.svg)

Thế thì không được bỏ sót điểm nào của tờ. Mỗi tờ có bao nhiêu điểm, Alice viết bấy nhiêu trang. Số trang bây giờ là một cặp $(x,A)$: một tờ được giữ $A$ và một điểm $x$ trên tờ ấy. Trên trang ghi $x$. Trang $(y,B)$ **đứng sau** trang $(x,A)$ nếu tờ $B$ nằm trong tờ $A$.

| Số trang | Trên trang ghi | Kể từ trang này gặp |
|---|---|---|
| $(a,\{a,b,c\})$ | $a$ | $a,b,c$ |
| $(b,\{a,b,c\})$ | $b$ | $a,b,c$ |
| $(c,\{a,b,c\})$ | $c$ | $a,b,c$ |
| $(a,\{a,b\})$ | $a$ | $a,b$ |
| $(b,\{a,b\})$ | $b$ | $a,b$ |

Hai trang cuối thì trang này đứng sau trang kia, mà trang kia cũng đứng sau trang này. Sách như thế trông lạ thật, nhưng trong ba luật của chữ "sau", không luật nào cấm.

![Hình 4. Năm trang. Trong cùng một khung, trang nào cũng đứng sau mọi trang còn lại. Các trang ở khung dưới đứng sau mọi trang ở khung trên.](figs/04-vi.svg)

Hai trang $(x,A)$ và $(y,B)$ có luôn có một trang chung đứng sau không? Lấy phần chung $A\cap B$. Chiếc rây giữ phần chung ấy, nên nó không trống, và trên đó có một điểm $z$. Trang $(z,A\cap B)$ đứng sau cả hai. Ở đây các luật của chiếc rây đều phải ra tay, thế mà Alice cứ tưởng người ta đặt ra chúng chỉ để làm khổ Oliver.

## Sang rồi về

Giờ đến lúc thử. Lấy một trang $(x,A)$ bất kỳ. Kể từ đó gặp những điểm nào? Trang đứng sau thì có tờ nằm trong $A$, nên chỉ gặp điểm của $A$. Mà điểm $y$ nào của $A$ cũng gặp, vì có trang $(y,A)$, và trang này đứng sau, do $A$ nằm trong $A$. Vậy cái đuôi kể từ trang $(x,A)$ đúng là $A$. Các đuôi của cuốn nhật ký mới đúng là những tờ được giữ. Từ chiếc rây sang nhật ký rồi trở về, ta gặp lại đúng chiếc rây cũ, không sai một tờ.

Theo chiều ngược lại thì không được như thế. Ông Moore đem mười năm của mình sang giá bên phải, rồi Alice chép tờ giấy duy nhất ấy trở lại thành nhật ký. Tờ có hai căn lều thì cho hai trang, $(0,\{0,1\})$ và $(1,\{0,1\})$. Bà thư ký thích mê cuốn sách mỏng. Ông Moore xin một chiếc ghế.

![Hình 5. Hàng trên, từ chiếc rây sang nhật ký rồi về: vẫn chiếc rây ấy. Hàng dưới, từ nhật ký sang chiếc rây rồi về: một cuốn nhật ký khác, có cùng giới hạn và cùng điểm tụ.](figs/05-vi.svg)

Vậy mà về chuyện tới nơi, hai trang nói được đúng bằng mười năm. Mọi câu hỏi kiểu "rốt cuộc ông ấy có ở hẳn trong đó không?" đều được trả lời như nhau.

::: {.verse}
**Hai giá sách**

| Giá bên trái nhớ từng ngày,
| Trang kia viết trước, trang này viết sau.
| Giá bên phải đã quên lâu,
| Chỉ còn một xấp, ngày đâu mất rồi.
|
| Hỏi rằng đường ấy tới nơi
| Nào không, hai giá trả lời giống nhau.
| Nghỉ đâu, mất mấy đêm thâu,
| Xin sang bên trái, phải đâu biết gì.
:::

## Ít trang hơn, nhiều tờ hơn

Giả sử từ cuốn $1,0,1,0,\ldots$ của ông anh họ, ông Moore chỉ chép lại những trang số chẵn. Ông được $0,0,0,\ldots$ Một nửa số trang đã mất. Oliver tin chắc xấp giấy cũng phải mất một nửa.

| Nhật ký | Các trang | Chiếc rây giữ |
|---|---|---|
| của ông anh họ | đủ cả | $\{0,1\}$ |
| bản chép lại | chỉ trang chẵn | $\{0\}$ và $\{0,1\}$ |

Xấp giấy lại dày lên. Ít trang hơn thì ít chuyện xảy ra hơn, nên nhiều điều thành chắc chắn hơn. Nói chung, điều gì đúng với cuốn nhật ký kể từ một trang nào đó, thì cũng đúng với mọi lưới con, kể từ một trang nào đó của lưới con. Vậy chiếc rây của lưới con mịn hơn chiếc rây của cuốn nhật ký. Chiều kia cũng đúng: với mỗi chiếc rây mịn hơn, có thể trích từ cuốn nhật ký ra một lưới con cho đúng chiếc rây ấy. "Có một lưới con đi tới $p$" và "có một bộ lọc mịn hơn đi tới $p$" lại là một câu trong hai thứ tiếng.

![Hình 6. Nhật ký của ông anh họ và bản chép các trang chẵn, bên cạnh là chiếc rây của mỗi cuốn. Cuốn ngắn hơn có chiếc rây giữ nhiều hơn.](figs/06-vi.svg)

## Việc nào dùng giá nào

Bấy giờ bà thư ký muốn đốt bớt một giá. Nhưng giá nào cũng làm được một việc mà giá kia làm rất vụng.

Với nhật ký thì tính toán được. Nếu hai cuốn có cùng bộ số trang, các số được ghi là $x_\alpha\to p$ và $y_\alpha\to q$, thì cứ cộng từng trang với nhau là được $x_\alpha+y_\alpha\to p+q$. Một chứng minh về dãy thường chỉ cần viết $\alpha$ thay cho $n$ là xong. Còn túi hóa đơn thì từ lúc ra đời đã là nhật ký.

Với chiếc rây thì không phải chọn. Để tới tấm thẻ đỏ, ông Moore phải chọn cho mỗi lân cận một thẻ trắng, còn Victor thì lấy tất. Lại có thể nhìn bao quát mọi chiếc rây trên một không gian $X$. Mỗi chiếc là một tập gồm những tập con của $X$, nên tất cả gộp lại cũng thành một tập hợp, và ta hỏi được chiếc nào chứa chiếc nào. Tất cả các cuốn nhật ký thì không gộp thành một tập hợp được, vì luôn còn những kiểu số trang dài hơn nữa. Vậy ai muốn tìm chiếc lớn nhất thì phải sang giá bên phải.

Alice treo lên cửa một cuốn từ điển.

| Nhật ký (lưới) | Chiếc rây (bộ lọc) |
|---|---|
| kể từ một trang nào đó, ở hẳn trong $A$ | giữ $A$ |
| sau trang nào cũng còn lúc ở trong $A$ | $A$ có điểm chung với mọi tờ được giữ |
| hội tụ đến $p$ | giữ mọi lân cận của $p$ |
| điểm tụ | nằm trong bao đóng của mọi tờ được giữ |
| lưới con | bộ lọc mịn hơn |
| cho các điểm được ghi đi qua cỗ máy $f$ | ảnh của bộ lọc |

## Con đường đã đi

![Hình 7. Từ giá bên trái sang giá bên phải rồi trở về.](figs/07-vi.svg)

Tối đến, Oliver ngồi giữa hai giá sách, chép lại những bản đã chép. Cậu lấy các trang chẵn, rồi cứ hai trang trong số ấy lấy một, rồi lại hai trang lấy một. Nhật ký mỏng dần, còn xấp giấy bên phải thì dày lên toàn những điều chắc chắn. Cậu muốn biết chuyện này có chỗ dừng không. Một chiếc rây không thể thêm vào được gì nữa thì trông như thế nào?

## Bí mật toán học

> **Từ lưới sang bộ lọc.** Với lưới $(x_\alpha)$, đặt $T_\alpha=\{x_\beta:\beta\succeq\alpha\}$. Các tập chứa một $T_\alpha$ nào đó làm thành bộ lọc đuôi $\mathcal F$, và $A\in\mathcal F$ khi và chỉ khi lưới ở hẳn trong $A$ kể từ một chỉ số nào đó.
>
> **Từ bộ lọc sang lưới.** Với bộ lọc $\mathcal F$, lấy các cặp $(x,A)$ có $x\in A\in\mathcal F$, với $(x,A)\preceq(y,B)$ nếu $B\subseteq A$, và lấy lưới đưa $(x,A)$ đến $x$. Bộ lọc đuôi của lưới này lại là $\mathcal F$.
>
> **Cùng giới hạn.** Một lưới và bộ lọc đuôi của nó có cùng giới hạn và cùng điểm tụ. Một bộ lọc và lưới của nó cũng vậy.
>
> **Lưới con.** Bộ lọc đuôi của lưới con chứa bộ lọc đuôi của lưới. Mỗi bộ lọc chứa bộ lọc đuôi của một lưới là bộ lọc đuôi của một lưới con.

Hãy đọc $T_\alpha$ là "mọi điểm được ghi kể từ trang $\alpha$". Ký hiệu $\in$ nghĩa là "là phần tử của", vậy $x\in A\in\mathcal F$ nói rằng $x$ nằm trên tờ $A$ và tờ $A$ được giữ. Như trước, $\alpha\preceq\beta$ và $\beta\succeq\alpha$ đều nói rằng $\beta$ đứng sau $\alpha$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đuôi | Một tờ có mọi điểm được ghi kể từ một trang | Đi từ giá bên trái sang giá bên phải |
| Số trang $(x,A)$ | Mỗi tờ có bao nhiêu điểm thì bấy nhiêu trang | Đi từ giá bên phải sang giá bên trái |
| Sang rồi về | Mười năm thành hai trang | Biết mất gì: mất thứ tự và số lần, không mất giới hạn nào |
| Lưới con và bộ lọc mịn hơn | Ít trang hơn, nhiều điều chắc chắn hơn | Đi tới một điểm tụ trong cả hai thứ tiếng |
| Hai thứ tiếng | Cuốn từ điển treo trên cửa | Chứng minh nào dùng thứ tiếng nào ngắn hơn thì dùng |

## Thử nghĩ xem

1. Một cuốn nhật ký ghi $a,b,c,a,a,a,\ldots$, kể từ trang $4$ chỉ toàn $a$. Chiếc rây của nó trên ba viên đá giữ những gì?
2. Một chiếc rây chỉ giữ tờ $\{a,b,c\}$. Nhật ký của nó có mấy trang, trang nào đứng sau trang nào?
3. Một chiếc rây trên ba viên đá được xây trên $\{b,c\}$. Oliver chỉ ghi một điểm cho mỗi tờ. Dịch ngược lại thì có thể được những chiếc rây nào?

::: {.answers}
**Lời giải.** 1. Cái đuôi kể từ trang $4$ là $\{a\}$. Vậy mọi tập có $a$ đều được giữ: $\{a\},\{a,b\},\{a,c\},\{a,b,c\}$. Ba trang đầu không để lại dấu vết gì. 2. Ba trang, $(a,X)$, $(b,X)$ và $(c,X)$ với $X=\{a,b,c\}$. Trang nào cũng đứng sau mọi trang còn lại, vì $X$ nằm trong $X$. 3. Với $\{b,c\}$, cậu ghi $b$ hoặc $c$. Trang ấy đứng sau cùng, nên ta được chiếc rây xây trên $\{b\}$ hoặc chiếc xây trên $\{c\}$. Với $\{a,b,c\}$, cậu ghi gì cũng vậy. Chiếc rây đúng thì không bao giờ được.
:::

## Ghi chú lịch sử

**Cuốn sách viết xong ở nơi khác.** Giá sách bên trái mang tên "lưới" là nhờ J. L. Kelley. Đại học California đòi mọi người làm việc ở trường phải tuyên thệ rằng mình chưa bao giờ là đảng viên Đảng Cộng sản. Kelley đúng là chưa bao giờ, nhưng ông không chịu thề, và năm 1950 ông mất việc. Ông tìm được một chỗ hai năm ở đại học Tulane, và ở đó ông viết xong cuốn "General Topology", ra mắt năm 1955. Nhiều thế hệ sinh viên đã nhờ cuốn sách ấy mà học cách đi cùng lưới. Cuối năm 1952, tòa án tuyên bố lời thề ấy trái hiến pháp, và năm 1953 Kelley trở lại Berkeley. Còn về bộ lọc, trang 83 của cuốn sách ghi công cho Henri Cartan ở Pháp. Vậy là trong cuốn ấy, hai giá sách đã đứng cạnh nhau.

*Nguồn: J. J. O'Connor và E. F. Robertson, "John Leroy Kelley", MacTutor History of Mathematics Archive; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (F)".*
