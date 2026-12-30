---
title: Cánh cổng vừa mở vừa đóng
form: 2
---

Tấm biển trên cổng vườn nhà bà Margaret do ba người viết, và cả ba đang giận nhau. Người thứ nhất viết MỞ, người thứ hai viết ĐÓNG. Người thứ ba thích hòa thuận, nên đêm qua đã chen thêm chữ VÀ vào giữa.

Alice và Oliver đứng nhìn tấm biển. Tối hôm trước hai bạn đã đến nơi, nhà A nằm sau bức tường này, giữa vườn hồng, nhà B cũng thế. Oliver bảo một cánh cổng thì không thể vừa mở vừa đóng. Cậu đẩy, cổng mở ra. Cậu kéo, cổng đóng lại. Chẳng có lúc nào cổng vừa thế này vừa thế kia.

Bà Margaret làm vườn đặt bình tưới xuống. "Cháu đang nhìn vào tấm gỗ," bà bảo cậu. "Tấm biển nói về khu vườn kia mà." Bà nói biển viết đúng, và chỉ có người thứ ba là hiểu. Làm sao một nơi có thể vừa mở vừa đóng?

## Hỏi thăm những người còn lại

Khu Vườn là một khu phố của thị trấn trên tấm bản đồ cao su. Vậy ở nhà A cũng như nhà B, mỗi người đều còn một khoảng quanh mình ở mọi phía, và cả khoảng ấy thuộc khu Vườn. Tập hợp như vậy gọi là mở. Người thứ nhất viết theo ý đó.

Người thứ hai thì hỏi đến những người ở nơi khác. Những người còn lại là ai? Là C và D, khu Cảng. Khu Cảng cũng là một khu phố, nên mỗi người bên ngoài đều còn một khoảng quanh mình không dính gì đến khu Vườn. Khi đó chính khu Vườn được gọi là **đóng**. Chữ này không cho biết bản thân tập hợp có mở hay không. Chữ này nói rằng phần còn lại thì mở: **một tập là đóng nếu tập tất cả các điểm nằm ngoài nó là mở.**

Vậy mỗi tập hợp phải trả lời hai câu hỏi, một câu về người của mình, một câu về những người còn lại, và có bốn cách ghép hai câu trả lời.

| Tập hợp | Có mở không? | Phần còn lại | Có đóng không? |
|---|---|---|---|
| khu Vườn $\{A,B\}$ | có | $\{C,D\}$, là khu phố | có |
| nhà A, cùng thị trấn ấy | không | $\{B,C,D\}$, không là khu phố | không |
| nhà ông thổi kèn, $\{1\}$ | có | $\{0\}$, không là khu phố | không |
| nhà bên cạnh, $\{0\}$ | không | $\{1\}$, là khu phố | có |

Hai hàng cuối là thị trấn trong Truyện 1.1, chỉ có ba khu phố $\varnothing$, $\{1\}$ và $\{0,1\}$. Cả thị trấn và tập rỗng thì lúc nào cũng vừa mở vừa đóng, vì bỏ cái này đi thì phần còn lại đúng là cái kia.

Nhiều người cũng nhầm như Oliver. Trong nhà, cánh cửa nào không mở thì là đóng. Còn ở đây, "không mở" và "đóng" là hai chuyện khác nhau, và cậu đành quên cánh cửa đi.

Trên con đường mà ở mỗi số có một người, chuyện này dễ thấy hơn. Các số từ $0$ đến $1$, kể cả hai đầu, làm thành một tập đóng. Một người bên ngoài, chẳng hạn ở số $1{,}01$, còn một khoảng quanh mình không chạm vào tập ấy, chẳng hạn từ $1{,}005$ đến $1{,}02$. Bỏ hai đầu đi thì ta được một tập mở. Nếu chỉ giữ lại đầu $0$ thì tập không mở cũng không đóng: $0$ không có khoảng nào nằm trong tập, còn $1$ ở bên ngoài thì không có khoảng nào tránh được tập.

![Hình 1. Ba tập hợp trên con đường. Chấm đặc thuộc tập hợp, chấm rỗng thì không. Đoạn màu cam là khoảng quanh một người ở bên ngoài.](figs/01-vi.svg)

Tập đóng cũng có luật, nhưng không cần học thêm, vì đó là ba điều luật của xứ sở này nhìn từ bên ngoài. Ai ở ngoài hợp của nhiều tập? Người ở ngoài tập thứ nhất, ngoài cả tập thứ hai, cứ thế. Vậy phần ngoài của hợp là giao của các phần ngoài, và phần ngoài của giao là hợp của các phần ngoài. Với tập mở, muốn lấy hợp bao nhiêu tập cũng được, còn giao thì chỉ lấy được hữu hạn. Với tập đóng thì ngược lại. **Giao của bao nhiêu tập đóng cũng đóng, và hợp của hữu hạn tập đóng thì đóng.**

Hợp của vô số tập đóng có thể không đóng. Hãy lấy các đoạn từ $\frac12$ đến $1$, từ $\frac13$ đến $1$, từ $\frac14$ đến $1$, cứ thế mãi, đoạn nào cũng kể cả hai đầu. Gộp tất cả lại, ta được mọi số từ $0$ đến $1$, chỉ trừ số $0$. Lúc này $0$ ở bên ngoài, nhưng khoảng nào quanh $0$ cũng chạm vào một đoạn nào đó.

## Giờ tập kèn

Chín giờ sáng, sau hàng rào có tiếng kèn đồng vang lên. Dân trong vườn có một quy ước cho chuyện này. **Một nhà bị ồn nếu khu phố nào chứa nhà ấy cũng có người thổi kèn.** Ai có được dù chỉ một khu phố không có người thổi kèn thì cứ sang đó mà ngồi, và coi như không bị ồn.

Bà Margaret vẽ con ngõ phía sau vườn. Ngõ có bốn nhà, cũng đặt tên A, B, C và D, nhưng đây là một thị trấn khác, có danh sách khác. Ở đây các khu phố là $\{B\}$, $\{A,B\}$, $\{B,C\}$, $\{D\}$ cùng với mọi hợp của chúng, và không còn khu nào khác. Ông thổi kèn ở nhà B.

Nhà D có khu yên tĩnh là $\{D\}$. Nhà A xem hết các khu phố của mình, khu nào có A cũng có cả B, vậy nhà A bị ồn. Nhà C cũng thế, còn ông ở nhà B thì tự làm ồn mình. Vậy một ông thổi kèn ở B làm ồn $\{A,B,C\}$.

![Hình 2. Con ngõ, với khu phố nhỏ nhất của mỗi nhà. Ông thổi kèn ở nhà B. Chỉ nhà D có một khu phố không có ông.](figs/02-vi.svg)

Nếu những người thổi kèn ở trong các nhà của một tập $M$, thì tập tất cả các nhà bị ồn gọi là **bao đóng** của $M$, viết là $\overline M$. Tên gọi hứa rằng tập này đóng, và đúng như vậy. Mỗi nhà không bị ồn có một khu yên tĩnh. Gộp tất cả các khu yên tĩnh ấy lại thì được một hợp, và trong hợp ấy không ai bị ồn. Vậy phần ngoài của $\overline M$ là mở.

Và không có tập đóng nào nhỏ hơn làm được việc này. Giả sử một tập đóng $F$ chứa hết những người thổi kèn. Khi đó phần ngoài của $F$ là một khu phố không có người thổi kèn, và ai ở đó cũng được yên. Vậy nhà nào bị ồn cũng nằm trong $F$. **Bao đóng là tập đóng nhỏ nhất chứa $M$.**

::: {.verse}
**Từ chín đến mười giờ**

| Chín giờ kèn nổi vang rền,
| Ai còn khu vắng, sang bên ấy ngồi.
| Có nhà dò mãi, than ôi,
| Khu nào cũng có kèn rồi, còn đâu!
| Nắng mưa nghe đủ từ đầu,
| Mười giờ kèn nghỉ, nhìn nhau thở phào.
:::

Sau đó ông thổi kèn lần lượt sang chơi các nhà khác, và Alice ghi lại những nhà nào bị ồn.

| Ông thổi kèn ở nhà | Nhà bị ồn | Vì sao |
|---|---|---|
| A | A | B có khu $\{B\}$, còn C có khu $\{B,C\}$ |
| B | A, B, C | A và C không có khu nào vắng B |
| C | C | A có khu $\{A,B\}$ |
| D | D | các nhà khác đều có khu vắng D |

Tiếng kèn từ B sang được A, nhưng từ A lại không sang được B. Nếu đo bằng khoảng cách thì không thể có chuyện ấy, vì từ A đến B xa bao nhiêu thì từ B đến A cũng xa bấy nhiêu. Một danh sách khu phố thì không bắt buộc phải công bằng như cây thước.

Còn trên con đường? Nếu ở mỗi số giữa $0$ và $1$ có một người thổi kèn, không kể hai đầu, thì $0$ và $1$ cũng bị ồn, ngoài ra không còn ai. Nếu ở mỗi phân số có một người thổi kèn thì cả con đường đều bị ồn, vì giữa hai số bất kỳ luôn có một phân số. Một tập mà bao đóng là cả không gian gọi là tập **trù mật**. Các số thập phân có hữu hạn chữ số, như $3{,}14$, cũng trù mật. Máy tính bỏ túi chỉ biết những số như thế, vậy mà chỉ cần đủ nhiều chữ số thì khoảng nào quanh một số bất kỳ cũng có một số thập phân như vậy.

## Bên trong, bên ngoài và trên biên

Ta hỏi lại câu hỏi của người thứ nhất, nhưng hỏi từng nhà một. Những người nào của $M$ có cả một khu phố nằm gọn trong $M$? Họ hợp thành **phần trong** của $M$, viết là $\operatorname{int}M$. Đó là hợp của mọi khu phố nằm trong $M$, nên là tập mở lớn nhất nằm trong $M$. Phần trong và bao đóng đi đôi với nhau. Nhà nào không bị $M$ làm ồn thì có một khu phố nằm trong phần còn lại, vậy phần ngoài của $\overline M$ chính là phần trong của phần còn lại.

Những gì thuộc $\overline M$ mà không thuộc $\operatorname{int}M$ gọi là **biên**, viết là $\partial M$. Người ở trên biên không có khu phố nào nằm gọn trong $M$, cũng không có khu nào nằm hẳn ngoài $M$. Trên con đường, hãy lấy các số từ $0$ đến $1$, bỏ số $1$, rồi thêm riêng số $2$.

![Hình 3. Tập M trên con đường, bao đóng, phần trong và biên của M. Điểm 2 thuộc M nhưng không có khoảng nào quanh mình nằm trong M.](figs/03-vi.svg)

Ta quen nghĩ biên là một đường mảnh. Nhưng trong con ngõ, với $M=\{B\}$, biên là nhà A và nhà C, có người ở đàng hoàng. Với tập tất cả các phân số thì biên là cả con đường. Phần trong của tập ấy rỗng, vì khoảng nào cũng có những số không phải phân số, còn bao đóng là tất cả.

Còn một điểm khác nhau nho nhỏ. Các số $\frac12,\frac13,\frac14$, cứ thế mãi, làm ồn số $0$, dù ở $0$ không có ai thổi kèn. Số $\frac12$ cũng bị ồn, nhưng chỉ do chính mình: số ấy có một khu phố không có người thổi kèn nào khác. Nếu khu phố nào chứa một điểm cũng chứa một phần tử của $M$ *khác chính điểm ấy*, thì điểm ấy gọi là **điểm giới hạn** của $M$. Vậy $0$ là điểm giới hạn, còn $\frac12$ thì không. Bao đóng gồm $M$ và các điểm giới hạn của $M$.

## Bốn quy tắc trên hàng rào

Dân trong vườn ghi lại tất cả những gì họ biết về tiếng ồn, vỏn vẹn bốn dòng.

1. Không ai thổi kèn thì không ai bị ồn: $\overline\varnothing=\varnothing$.
2. Người thổi kèn nào cũng tự làm ồn mình: $M\subseteq\overline M$.
3. Nếu tất cả những nhà bị ồn cũng thổi kèn theo thì không có thêm nhà nào bị ồn: $\overline{\overline M}=\overline M$.
4. Hai ban nhạc cùng thổi thì làm ồn đúng những nhà mà một trong hai ban làm ồn: $\overline{M\cup N}=\overline M\cup\overline N$.

Quy tắc thứ ba đúng vì $\overline M$ vốn đã đóng. Quy tắc thứ tư thì phải nhờ đến một điều luật của xứ sở. Giả sử một nhà có một khu phố vắng ban nhạc thứ nhất và một khu phố khác vắng ban nhạc thứ hai. Theo luật thứ ba, phần chung của hai khu ấy cũng là một khu phố, và ở đó không ban nào thổi.

Với vô số ban nhạc thì không còn đúng nữa. Người thổi kèn ở số $\frac12$ chỉ làm ồn chính mình, người ở $\frac13$ và người ở $\frac14$ cũng thế. Khi tất cả cùng thổi thì số $0$ bị ồn. Vậy mà không một ai trong số họ, nếu chỉ thổi một mình, làm ồn được số $0$.

Danh sách khu phố và các quy tắc về tiếng ồn nói cùng một điều. Giả sử có người cho ta biết, với mỗi tập $M$, những nhà nào bị ồn, và các câu trả lời tuân theo bốn quy tắc. Khi đó có đúng một tô pô cho ra những câu trả lời ấy: tập đóng là những tập không làm ồn ai khác ngoài mình. Đó là một định lý của Kuratowski, và ở đây ta bỏ qua phần chứng minh.

## Hai con dấu

Trong nhà kho, Oliver tìm được hai con dấu dùng cho bản vẽ vườn. Đóng con dấu ĐÓNG thì được bao đóng của bản vẽ. Đóng con dấu ĐỔI thì được phần mà bản vẽ bỏ ra ngoài. Cậu đặt bản vẽ một tập hợp xuống sàn, đóng dấu, rồi xếp mỗi tờ mới cạnh tờ trước. Cậu đã xin sẵn một trăm tờ giấy.

Đóng dấu ĐỔI hai lần thì được lại tờ cũ, còn đóng dấu ĐÓNG hai lần thì cũng như một lần. Vậy chỉ còn cách dùng xen kẽ: ĐÓNG, ĐỔI, ĐÓNG, ĐỔI. Oliver chọn một tập càng kỳ quặc càng tốt: các số từ $0$ đến $1$ và từ $1$ đến $2$, không kể các đầu, thêm điểm $3$, thêm mọi phân số nằm giữa $4$ và $5$. Sau sáu lần đóng dấu, trên sàn có bảy tờ khác nhau. Đóng lần nữa thì tờ thứ tư hiện ra trở lại. Cậu làm lại từ đầu, lần này bắt đầu bằng con dấu ĐỔI, và được bảy tờ khác, rồi lại gặp tờ cũ. Cậu dùng hết mười bốn tờ.

![Hình 4. Mười bốn tờ giấy. Bên trái là tập ban đầu và sáu tờ tiếp theo, bên phải là phần ngoài và sáu tờ tiếp theo. Đoạn màu nhạt từ 4 đến 5 chỉ có phân số, hoặc chỉ có những số còn lại.](figs/04-vi.svg)

Cậu dừng quá sớm, hay tập ấy chưa đủ kỳ quặc? Không tập nào, trong không gian nào, cho hơn $14$ tờ. Muốn biết vì sao, hãy nhìn tờ thứ tư. Đó là bao đóng của tờ thứ ba, mà tờ thứ ba là một tập mở, vì là phần ngoài của một tập đóng. Gọi tờ thứ ba là $U$ và đặt $D=\overline U$. Hãy lấy phần trong của $D$ rồi lại lấy bao đóng. Các lần đóng dấu tiếp theo làm đúng việc ấy, vì ĐỔI, ĐÓNG, ĐỔI liền nhau thì cho phần trong. Phần trong của $D$ chứa $U$, vì $U$ là một tập mở nằm trong $D$. Vậy bao đóng của phần trong ấy chứa cả $\overline U=D$. Và bao đóng ấy không thể lớn hơn $D$, vì $D$ đóng và chứa phần trong của mình. Vậy ta lại được $D$, tức là tờ thứ tư. Sau tờ thứ bảy không còn gì mới.

![Hình 5. Hai dãy đóng dấu. Sau tờ thứ bảy, con dấu ĐÓNG đưa ta trở lại tờ thứ tư.](figs/05-vi.svg)

Dãy bắt đầu từ $M$ có nhiều nhất $7$ tờ, dãy bắt đầu từ phần ngoài của $M$ cũng $7$ tờ, và không có dãy thứ ba.

## Con đường đã đi

![Hình 6. Từ tấm biển trên cổng đến mười bốn tờ giấy.](figs/06-vi.svg)

Tám mươi sáu tờ còn lại được đem trả về nhà kho. Trên tờ cuối cùng đã dùng, Oliver viết:

::: {.verse}
**Mười bốn tờ**

| ĐỔI rồi lại ĐÓNG liền tay,
| Giấy nằm la liệt, hết ngày chưa thôi.
| Bảy tờ vẫn mới tinh khôi,
| Tờ sau nhìn lại: quen rồi, tờ tư!
| Bên kia cũng bảy, y như,
| Vẹn mười bốn tấm, chẳng dư tấm nào.
:::

Tấm biển trên cổng được giữ nguyên. Buổi tối, người thứ ba xách hộp sơn đi ngang qua, và Oliver nhờ ông viết một tấm biển cho nhà A, nơi cậu đang ở. Ông xem lại cái bảng rồi viết: KHÔNG MỞ, KHÔNG ĐÓNG.

Alice nghĩ đến những người thổi kèn ở $\frac12$, $\frac13$, $\frac14$, cứ thế mãi. Cô định nói rằng họ càng lúc càng gần $0$. Nhưng cô vừa nói chữ "gần", mà ở xứ này làm gì có thước. Làm sao đến gần một ngôi nhà được, nếu không ai nói được gần là bao nhiêu?

## Bí mật toán học

> **Tập đóng:** $F\subseteq X$ là đóng nếu $X\setminus F$ mở. Khi đó $\varnothing$ và $X$ đóng, giao của các tập đóng bất kỳ là đóng, hợp của hữu hạn tập đóng cũng đóng.
>
> **Bao đóng:** $\overline M$ là tập đóng nhỏ nhất chứa $M$. Điểm $x$ thuộc $\overline M$ khi và chỉ khi mọi tập mở chứa $x$ đều gặp $M$. Nếu $\overline M=X$ thì $M$ **trù mật**.
>
> **Phần trong và biên:** $\operatorname{int}M$ là tập mở lớn nhất nằm trong $M$, và $\partial M=\overline M\setminus\operatorname{int}M$. Luôn có $X\setminus\overline M=\operatorname{int}(X\setminus M)$.
>
> **Điểm giới hạn:** $x$ là điểm giới hạn của $M$ nếu mọi tập mở chứa $x$ đều có một điểm của $M$ khác $x$. Bao đóng gồm $M$ và các điểm giới hạn của $M$.
>
> **Kuratowski:** bao đóng thỏa $\overline\varnothing=\varnothing$, $M\subseteq\overline M$, $\overline{\overline M}=\overline M$ và $\overline{M\cup N}=\overline M\cup\overline N$. Mỗi phép toán có bốn tính chất này là bao đóng của đúng một tô pô. Từ một tập, bao đóng và phần bù cho nhiều nhất $14$ tập.

Ký hiệu $\setminus$ nghĩa là "bỏ đi": $X\setminus F$ gồm mọi điểm của $X$ không thuộc $F$. Tập này còn gọi là phần bù của $F$, trong truyện là "phần còn lại" hay "phần ngoài". Hai tập gặp nhau nếu có ít nhất một điểm chung.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đóng | Người ở ngoài còn một khoảng tránh được tập ấy | Biết một tập giữ trọn mép của mình |
| Vừa mở vừa đóng | Tấm biển có chữ VÀ | Nhận ra thị trấn tách thành hai phần |
| Bao đóng $\overline M$ | Tất cả các nhà bị tiếng kèn làm ồn | Tập đóng nhỏ nhất chứa $M$ |
| Phần trong, biên | Ai có trọn một khu phố, ai không có bên nào | Chia một tập thành từng phần |
| Trù mật | Mỗi phân số một người thổi kèn | Dùng một phần các số để tới mọi số |
| Bốn quy tắc, 14 tờ | Hàng rào và hai con dấu | Tính toán với bao đóng |

## Thử nghĩ xem

1. Trên con phố không có điểm cuối (một khu phố hoặc rỗng, hoặc chỉ bỏ hữu hạn nhà), có người thổi kèn ở các nhà 1, 2 và 3. Những nhà nào bị ồn? Còn nếu nhà số chẵn nào cũng có người thổi kèn?
2. Trong thị trấn có tô pô rời rạc, mỗi nhà là một khu phố. Ở đó một ban nhạc làm ồn những ai? Hai con dấu cho bao nhiêu tờ khác nhau?
3. $\operatorname{int}(M\cup N)$ có luôn bằng hợp của $\operatorname{int}M$ và $\operatorname{int}N$ không? Hãy thử trong con ngõ với $M=\{A\}$ và $N=\{B\}$.

::: {.answers}
**Lời giải.** 1. Chỉ các nhà 1, 2 và 3, vì khu phố bỏ đúng ba nhà này là khu yên tĩnh. Nếu nhà số chẵn nào cũng có người thổi kèn thì mọi nhà đều bị ồn: một khu yên tĩnh sẽ phải bỏ vô số nhà. 2. Chỉ chính ban nhạc. Tập nào cũng đóng nên con dấu ĐÓNG không thay đổi gì, và chỉ có hai tờ, $M$ và phần còn lại. 3. Không. Phần trong của $\{A\}$ là tập rỗng, phần trong của $\{B\}$ là $\{B\}$, nhưng $\{A,B\}$ là một khu phố, nên A thuộc phần trong của hợp.
:::

## Ghi chú lịch sử

**Hai cách hiểu chữ mở.** Năm 1884, trong một bài báo viết bằng tiếng Pháp, Georg Cantor đưa ra tên gọi "tập đóng". Tên gọi "tập mở" ra đời muộn hơn, và lúc đầu không phải ai cũng hiểu như nhau. Năm 1905 Henri Lebesgue viết về "các tập mở, nghĩa là phần bù của các tập đóng". Năm sau, trong cuốn sách của William Henry Young và Grace Chisholm Young về các tập điểm, "mở" lại có nghĩa là "không đóng", giống như với cánh cửa. Theo cách nói ấy thì không cánh cổng nào vừa mở vừa đóng được. Cách của Lebesgue đã thắng, và từ đó người ta phải viết thêm chữ VÀ lên một số tấm biển.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C) and (O)".*
