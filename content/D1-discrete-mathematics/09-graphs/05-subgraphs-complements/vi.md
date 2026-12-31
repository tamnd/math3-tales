---
title: Bản đồ những cây cầu không có
form: 2
quote: "Cả đời tôi chưa xây cây cầu nào, thế mà riêng việc ấy đã chiếm hết một cái kệ."
by: "Tác giả quyển sách dày nhất phòng bản đồ"
---

Quyển sách dày nhất phòng bản đồ viết về những cây cầu không có. Sách nằm riêng trên một cái bàn, vì cái kệ đã sập. "Vịnh này có một trăm hòn đảo và một trăm năm mươi cây cầu," bà giữ bản đồ kể. "Cầu thì ghi hết hai trang. Bà cô của bà ghi phần còn lại."

Cặp đảo nào không có cầu thì được một mục trong sách, tất cả là $4800$ mục. Bởi vì một trăm đảo có $100\cdot99/2=4950$ cặp, mà chỉ $150$ cặp có cầu. Bà cô viết suốt ba mươi năm, và viết xong mục cuối cùng đúng ngày mừng thọ chín mươi.

Sáng nay trên quyển sách có hai mảnh giấy. Mảnh thứ nhất viết: Cattisk đang sơn lại, đóng cửa đến thứ sáu, xin gửi một bản đồ không có Cattisk. Mảnh thứ hai của các bác lái đò. Theo lệ cũ của bến cảng, đò chỉ được chạy giữa hai đảo không có cầu nối nhau, và các bác xin một bản đồ những tuyến đò được phép. Oliver nhận mảnh thứ nhất, Alice nhận mảnh thứ hai. Người ta được bỏ những gì ra khỏi một tấm bản đồ? Và thứ không có thì có vẽ ra được không?

## Những cây cầu cụt giữa nước

Cả hai mảnh giấy đều nói về năm hòn đảo ngoài khơi. Vẫn như mọi khi trong chương này, đảo là chấm, cầu là đường nối, còn chấm vẽ ở đâu thì không quan trọng. Các chấm là $a,b,c,d,e$, viết tắt của Allisk, Borrisk, Cattisk, Dunnisk và Emmisk. Các đường nối là $ab,ac,bc,cd,de$.

Oliver tẩy đảo Cattisk. Cậu tẩy thật sạch, rồi treo tấm bản đồ lên cho khô.

![Hình 1. Bản đồ của Oliver. Ba cây cầu dẫn đến một chỗ không có đảo nào.](figs/01-vi.svg)

::: {.verse}
**Ba cây cầu**

| Xóa đi một hòn đảo,
| Để lại ba cây cầu.
| Bác xe ngựa chẳng hỏi,
| Đánh thẳng xuống nước sâu.
|
| Đảo kia đã đi rồi,
| Cầu cũng đừng ở lại.
| Thiếu mất một bờ thôi,
| Con ngựa còn biết ngại.
:::

Đường nối là một cặp chấm. Mất một chấm thì không còn là cặp nữa. Vậy khi bỏ $c$, ta phải bỏ luôn ba đường $ac$, $bc$ và $cd$. Còn lại các chấm $a,b,d,e$ với hai đường $ab$ và $de$. Chiều ngược lại thì không bắt buộc như thế. Nếu chỉ đóng cây cầu $cd$, Cattisk và Dunnisk vẫn ở nguyên chỗ cũ.

Phần còn lại ấy có tên. **Đồ thị con** của một đồ thị $G$ gồm một số chấm của $G$ và một số đường của $G$, và đường nào được giữ thì giữ đủ cả hai đầu. Ta viết $H\subseteq G$, đọc là "$H$ nằm trong $G$".

| Ta lấy gì | Ta được gì | Có phải đồ thị con? |
|---|---|---|
| Các chấm $a,b,d,e$, các đường $ab,ac,bc,cd,de$ | Ba đường cụt giữa nước | Không |
| Các chấm $a,b,d,e$, các đường $ab,de$ | Bản đồ không có Cattisk | Phải |
| Cả năm chấm, các đường $ab,ac,bc,de$ | Cầu $cd$ đóng cửa | Phải |
| Các chấm $a,b,c$, các đường $ab,bc$ | Ba đảo, bỏ bớt đường $ac$ | Phải |

![Hình 2. Ba đồ thị con của cùng một bản đồ. Phần bị bỏ đi vẽ nét đứt màu xám.](figs/02-vi.svg)

Có hai loại hay dùng đến mức được đặt tên riêng. Nếu giữ hết các chấm và chỉ bỏ bớt đường, ta được **đồ thị con bao trùm**. Đó là bản đồ dành cho những ngày đóng cầu, như ở hàng thứ ba của bảng. Nếu ta chọn các chấm rồi buộc phải giữ mọi đường nối giữa chúng, ta được **đồ thị con cảm sinh**. Đó là bản đồ dành cho những ngày đóng đảo. Gọi $S$ là tập hợp các chấm được giữ, ta viết đồ thị ấy là $G[S]$. Hàng thứ hai của bảng chính là $G[\{a,b,d,e\}]$. Hàng thứ tư không thuộc loại nào. Nó không đủ các chấm, vì thiếu $d$ và $e$. Nó cũng không đủ mọi đường giữa các chấm được giữ, vì thiếu $ac$.

## Hai ông thanh tra

Trong đống giấy cũ, Oliver tìm ra một vụ cãi nhau. Ở phía bắc có bốn hòn đảo $p,q,r,s$, giữa hai đảo bất kỳ đều có cầu, cả thảy sáu cầu. Thành phố cử hai ông thanh tra đi trả lời câu hỏi: "Trong bản đồ này có vòng bốn chấm không?" Ông thứ nhất ghi *có*. Ông thứ hai ghi *không*. Ông nào cũng kèm một câu, khuyên ông kia đi khám mắt.

![Hình 3. Bốn hòn đảo với sáu cây cầu. Ông thứ nhất vẽ vòng p, q, r, s màu cam. Hai cầu ông đóng thì vẽ nét đứt màu xám.](figs/03-vi.svg)

Ông thứ nhất trông coi các cây cầu. Ông có quyền đóng cầu $pr$ và cầu $qs$, thế là còn lại vòng $p,q,r,s$. Ông thứ hai trông coi các hòn đảo. Ông có quyền đóng đảo, nhưng cầu giữa các đảo còn mở thì cứ mở. Giữ bốn đảo thì ông luôn có sáu cầu, giữ ba đảo thì có ba cầu. Ông không thể nào có được một vòng bốn chấm.

Cả hai đều đúng. Bản đồ có một vòng bốn chấm làm đồ thị con, nhưng không có vòng bốn chấm nào làm đồ thị con cảm sinh. Khi sách viết "chứa" mà không nói gì thêm, phần lớn là theo nghĩa thứ nhất. Chỗ nào quan trọng thì tốt nhất là hỏi lại.

Hai ông còn đếm xem mỗi người làm ra được bao nhiêu bản đồ. Ông thứ nhất phải quyết định cho từng cây cầu, mở hay đóng, sáu lần như vậy. Số đồ thị con bao trùm là

$$2\cdot2\cdot2\cdot2\cdot2\cdot2=2^6=64$$

Ông thứ hai quyết định cho từng hòn đảo trong bốn đảo. Như thế có $2^4=16$ cách, nhưng ông không tính tấm bản đồ đóng sạch, nên còn $15$. Tấm nào của ông cũng lại là đồ thị đầy đủ, nghĩa là hai chấm bất kỳ trên đó đều được nối.

## Tấm bản đồ kia

Trong khi ấy Alice bắt đầu việc của các bác lái đò. Cô định mang sổ đi thuyền tới từng đảo để hỏi. "Nhưng mình có bản đồ rồi mà," Oliver bảo. "Nó ghi chỗ nào có cầu, tức là nó cũng ghi chỗ nào không." Cậu nói đúng, và lần này không ai phải ướt áo.

Năm chấm có $5\cdot4/2=10$ cặp. Năm cặp có cầu. Năm cặp còn lại là $ad,ae,bd,be,ce$, và đó là những tuyến đò được phép. Trong Hình 4, các chấm xếp theo vòng tròn để không đường nào che đường nào.

![Hình 4. Bên trái là cầu, bên phải là đò. Cặp nào cũng nằm trên đúng một trong hai bản đồ.](figs/04-vi.svg)

Đồ thị bên phải là **đồ thị bù** của đồ thị bên trái. Nó có đúng những chấm ấy, và hai chấm được nối ở đây khi và chỉ khi chúng không được nối trong $G$. Ta viết $\overline G$, đọc là "G gạch ngang". "Bù" ở đây là bù vào chỗ còn thiếu.

| Đảo | Cầu đến | Đò đến | Cộng lại |
|---|---|---|---:|
| $a$ | $b,c$ | $d,e$ | $2+2=4$ |
| $b$ | $a,c$ | $d,e$ | $2+2=4$ |
| $c$ | $a,b,d$ | $e$ | $3+1=4$ |
| $d$ | $c,e$ | $a,b$ | $2+2=4$ |
| $e$ | $d$ | $a,b,c$ | $1+3=4$ |

Cột cuối không phải tình cờ. Với mỗi đảo còn bốn đảo khác, và muốn sang một đảo khác thì hoặc có cầu, hoặc có đò, không bao giờ có cả hai. Với $n$ chấm, hai bậc cộng lại là $n-1$. Cũng thế, mỗi cặp nằm trên đúng một trong hai bản đồ. Nếu $G$ có $m$ đường và $\overline G$ có $\overline m$ đường thì

$$m+\overline m=\frac{n(n-1)}2$$

Còn nếu lấy đồ thị bù của đồ thị bù? Cặp $ab$ có đường trong $G$, nên không có đường trong $\overline G$, nên lại có đường trong đồ thị bù của $\overline G$. Với cặp $ad$ thì là: không, có, không. Tấm bản đồ cũ trở về. Vậy quyển sách dày của bà cô và hai trang giấy mỏng nói cùng một chuyện. Điều này có ích: trong hai bản đồ như thế, ta chỉ cần cất tấm nào ít đường hơn.

## Bạn thân hóa người lạ

Ba đảo $a,b,c$ đôi một nối với nhau. Một tập hợp chấm như thế gọi là một **clique**, đọc là "cờ-lích", tiếng Pháp chỉ một nhóm bạn lúc nào cũng ngồi với nhau. Trên bản đồ đò thì giữa $a$, $b$ và $c$ không có đường nào. Một tập hợp chấm mà giữa chúng không có đường nào gọi là tập **độc lập**.

Lúc nào cũng vậy. Nếu mọi cặp trong một tập hợp đều được nối trong $G$ thì không cặp nào trong đó được nối trong $\overline G$, và ngược lại. Vậy tìm một lần được cả hai. Có lần ông trưởng cảng cần một nhóm thủy thủ không cãi nhau. Trên bản đồ của ông, đường nối nghĩa là hai người không chịu nổi nhau, và ông đi tìm một tập độc lập. Bà vợ vẽ đồ thị bù, ở đó đường nối nghĩa là hai người hợp nhau, và bà đi tìm một clique. Hai ông bà tìm ra đúng ba người như nhau.

Lấy một đồ thị hai phía như ở truyện 9.4, có đủ mọi cầu nối hai bên, thì đồ thị bù của nó rời thành hai mảnh. Trong Hình 5, hai đảo nằm bên này vịnh, ba đảo nằm bên kia, và giữa hai bên có đủ sáu cây cầu. Khi ấy đò chỉ chạy trong từng bên: một tuyến ở bên này, ba tuyến ở bên kia.

![Hình 5. Từ bên này sang bên kia đã đủ cầu, nên đò chỉ chạy trong từng bên.](figs/05-vi.svg)

Có tấm bản đồ nào giống hệt đồ thị bù của chính nó không? Nếu có thì hai bản đồ có số đường bằng nhau, mà cộng lại phải đủ mọi cặp. Vậy $n(n-1)/2$ phải là số chẵn. Với sáu chấm, con số ấy là $15$, nên không được. Với bốn chấm, đó là $6$, mỗi bản đồ ba đường. Ta lấy đường đi gồm các đường nối $12,23,34$. Những đường còn thiếu là $13,14,24$, và nếu đi từ $3$ sang $1$, sang $4$ rồi sang $2$, ta đi qua đủ cả ba. Đó lại là một đường đi bốn chấm.

![Hình 6. Đường đi bốn chấm và phần nó bỏ trống. Hành trình 3, 1, 4, 2 cũng là một đường đi.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Một đồ thị và đồ thị bù của nó chia nhau tất cả các cặp.](figs/07-vi.svg)

Thợ sơn có bản đồ của thợ sơn, các bác lái đò có bản đồ của mình, còn quyển sách dày có cái kệ mới. Trên trang trắng đầu sách, Alice chép lại điều cô học được từ nó.

::: {.verse}
**Hai tấm bản đồ**

| Tờ này vẽ những nhịp cầu,
|     Tờ kia vẽ chỗ nước sâu đò chờ.
| Chồng lên nhau khít hai tờ,
|     Cặp nào cũng có đôi bờ gặp nhau.
|
| Nơi nào chẳng bắc được cầu
|     Thì con đò nhỏ bắt đầu ra khơi.
:::

Oliver vẫn đang thử những bản đồ nhỏ, xem chúng bỏ trống những gì. Cậu vẽ một vòng năm chấm $1,2,3,4,5$. Các đường còn thiếu là $13,24,35,14,25$, và trên giấy hiện ra một ngôi sao năm cánh. "Bản đồ mới đây rồi," cậu nói và với tay lấy tờ giấy khác. Alice đếm. Năm chấm, năm đường, ở chấm nào cũng có hai đường, trên chiếc vòng cũng thế mà trên ngôi sao năm cánh cũng thế. Có thật đây là bản đồ mới không?

## Bí mật toán học

> **Đồ thị con:** $H$ là đồ thị con của $G$, viết $H\subseteq G$, nếu mọi đỉnh và mọi cạnh của $H$ đều thuộc $G$. Vì $H$ là một đồ thị, mỗi cạnh của $H$ có cả hai đầu nằm trong $H$.
>
> **Đồ thị con bao trùm:** đồ thị con có đủ mọi đỉnh của $G$.
>
> **Đồ thị con cảm sinh:** với một tập hợp đỉnh $S$, đồ thị $G[S]$ có các đỉnh là $S$ và có mọi cạnh của $G$ mà cả hai đầu nằm trong $S$.
>
> **Đồ thị bù:** $\overline G$ có cùng các đỉnh với $G$. Hai đỉnh khác nhau được nối trong $\overline G$ khi và chỉ khi chúng không được nối trong $G$.
>
> **Hai tổng:** nếu $G$ có $n$ đỉnh, $m$ cạnh và $\overline G$ có $\overline m$ cạnh thì $m+\overline m=n(n-1)/2$. Ở mỗi đỉnh, bậc trong $G$ và bậc trong $\overline G$ cộng lại bằng $n-1$.
>
> **Clique và tập độc lập:** trong một clique, hai đỉnh bất kỳ đều được nối. Trong một tập độc lập, không có hai đỉnh nào được nối. Clique của $G$ là tập độc lập của $\overline G$, và tập độc lập của $G$ là clique của $\overline G$.

Mọi đồ thị ở đây là đơn đồ thị, như ở truyện 9.2: giữa hai chấm có nhiều nhất một đường. Nếu có những cây cầu trùng nhau, câu hỏi "còn thiếu đường nào" sẽ không có câu trả lời.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Đồ thị con | Không có cầu cụt giữa nước | Cắt bản đồ mà không làm hỏng |
| Bao trùm | Đóng cầu, đảo vẫn mở | Tìm một mạng lưới rẻ hơn |
| Cảm sinh | Đóng đảo | Xem một nhóm đúng như nó vốn có |
| Đồ thị bù | Quyển sách về những gì không có | Biến chữ "không" thành một đường nối |
| Hai tổng | Hoặc cầu, hoặc đò | Kiểm tra đồ thị bù mà không cần vẽ |
| Clique, tập độc lập | Bạn thân hóa người lạ | Tìm cái này bằng cách tìm cái kia |

## Thử nghĩ xem

1. Vòng sáu chấm có sáu đường. Đồ thị bù của nó có bao nhiêu đường, và các bậc ở đó là bao nhiêu?
2. Một đồ thị đội được mũ của truyện 9.4: đường nào cũng có một đầu đỏ, một đầu trắng. Ta lấy một đồ thị con của nó. Đồ thị con ấy có đội được mũ không?
3. Trong một đồ thị $20$ chấm, chấm nào cũng có bậc $17$. Bạn muốn vẽ bản đồ nào trong hai bản đồ, và nó có bao nhiêu đường?

::: {.answers}
**Lời giải.** 1. Có $15-6=9$ đường. Trong vòng, bậc nào cũng là $2$, nên trong đồ thị bù bậc nào cũng là $5-2=3$. 2. Được. Cứ để mũ ở nguyên trên các chấm. Những đường còn lại đều là đường của đồ thị cũ, nên vẫn có một đầu đỏ và một đầu trắng. 3. Đồ thị bù. Ở đó bậc nào cũng là $19-17=2$, và theo bổ đề bắt tay nó có $20\cdot2/2=20$ đường. Bản đồ kia có $190-20=170$ đường.
:::

## Ghi chú lịch sử

**Bao nhiêu đồ thị giống phần bù của mình?** Đồ thị có cùng hình dạng với đồ thị bù của nó gọi là đồ thị tự bù. Năm 1963 nhà toán học R. C. Read công bố một bài báo về số lượng của chúng. Nếu hai đồ thị cùng hình dạng chỉ tính là một, thì có một đồ thị như thế với một chấm, không có với hai hay ba chấm, có một với bốn chấm, chính là đường đi trong truyện này, và có hai với năm chấm. Sáu và bảy chấm không có, tám chấm có $10$, chín chấm có $36$, mười hai chấm có $720$. Những chỗ trống ấy đến từ phép tính trong truyện: với sáu và bảy chấm, $n(n-1)/2$ là $15$ và $21$, mà số đường đã lẻ thì không chia đôi được.

*Nguồn: The On-Line Encyclopedia of Integer Sequences, dãy số A000171, trong đó dẫn bài của R. C. Read, "On the number of self-complementary graphs and digraphs", Journal of the London Mathematical Society 38 (1963), đọc ngày 31 tháng 12 năm 2026.*
