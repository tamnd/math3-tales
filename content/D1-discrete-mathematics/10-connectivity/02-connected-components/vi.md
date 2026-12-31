---
title: Những gì dính liền nhau
form: 2
quote: "Tôi chẳng thăm ai, cũng chẳng ai thăm tôi. Đôi bên rất hòa thuận."
by: "Người gác bến đò J"
---

Ở bến đò cuối cùng, có một ông đang rót trà mời chính mình, và ông cảm ơn mình rất lịch sự. Đúng lúc ấy, mũi một chiếc thuyền con từ trong sương mù thò ra, hất đổ bình sữa của ông.

Trên thuyền có bà Brennisk, Alice, Oliver và mười ổ bánh mì. Ngoài khơi vịnh, Quần đảo có mười bến đò, mỗi bến là một hòn đảo tí xíu với một người gác và một túp lều. Các bến không có tên, chỉ có một chữ cái sơn trên cọc, từ A đến J, vì bác lái đò ngại đánh vần. Sáng nay sương dày đến nỗi đò nằm lại trong cảng, còn mười người gác thì ngồi chờ bữa sáng.

Bà Brennisk không muốn cập bến mười lần. Mỗi lần cập bến trong sương lại tróc một mảng sơn, và ở bến J thì vừa mất thêm một bình sữa. Nhưng có những bến nối với nhau bằng cầu. Bánh mì qua cầu gần như tự đi được: người gác này chuyền sang cho người gác kia. Thế là buổi sáng có một câu hỏi. **Thuyền phải cập bến bao nhiêu lần thì ai cũng có bánh?**

## Ai sang thăm được ai?

Trong sổ của bà Brennisk có ghi các cây cầu, và Oliver đọc to lên. Có bảy cây: A với B, B với C, C với D, D với A, E với F, F với G, và H với I. Bến J không có cây cầu nào.

![Hình 1. Mười bến đò và bảy cây cầu giữa những vệt sương. Không cây cầu nào chạm đến J.](figs/01-vi.svg)

Ông gác bến J không coi đó là điều bất hạnh. Cứ thứ Ba, ông gửi cho mình một tấm thiệp mời uống trà, và ông chưa từ chối lần nào. Ta hãy bắt đầu từ ông, vì ông đã nắm được quy tắc thứ nhất của việc thăm hỏi.

Ta nói từ một bến **đi đến được** bến khác nếu có một đường đi nào đó, qua các cây cầu, dẫn tới đó. Không nhất thiết phải là một cây cầu duy nhất. Giữa A và C không có cầu, nhưng ghé qua B thì vẫn sang được mà chân không ướt. Khi ấy có ba điều luôn luôn đúng:

| Quy tắc | Vì sao | Ví dụ |
|---|---|---|
| Ai cũng đến được với chính mình | Đường đi có độ dài 0 là đủ | J đến J |
| X đến được Y thì Y đến được X | Quay về qua đúng những cây cầu ấy | A sang C, và C sang A |
| X đến được Y, Y đến được Z thì X đến được Z | Đi hết đường này thì đi tiếp đường kia | E sang F, F sang G, nên E sang G |

![Hình 2. Ba quy tắc thăm hỏi: đến với chính mình, quay về, và đi qua một người thứ ba.](figs/02-vi.svg)

Mối quan hệ có đủ ba tính chất ấy gọi là **quan hệ tương đương**. Nó luôn chia mọi vật thành từng nhóm, không vật nào ở trong hai nhóm. Ở đây ta thấy ngay lý do. Giả sử có một người gác Y thuộc cả hai nhóm. Khi ấy, ai trong nhóm thứ nhất cũng sang được chỗ Y, rồi từ Y sang được chỗ mọi người trong nhóm thứ hai. Thế thì ngay từ đầu chỉ có một nhóm.

## Bốn nhóm

Oliver bắt đầu từ A và ghi lại tất cả những bến đi đến được từ đó: A, B, C, D. Chữ đầu tiên còn thiếu là E, và theo E có F với G. Tiếp theo là H cùng với I. Cuối cùng là J, một mình với ấm trà.

| Nhóm | Các bến | Số cầu | Số bánh |
|---|---|---:|---:|
| 1 | A, B, C, D | 4 | 4 |
| 2 | E, F, G | 2 | 3 |
| 3 | H, I | 1 | 2 |
| 4 | J | 0 | 1 |

Mỗi nhóm như vậy gọi là một **thành phần liên thông**, nói gọn là thành phần: một bến cùng với tất cả những bến đi đến được từ bến ấy. Bến không có cầu thì tự làm thành một thành phần.

![Hình 3. Bốn thành phần, nên thuyền cập bến bốn lần. Trong mỗi thành phần, cập bến nào cũng được.](figs/03-vi.svg)

Vậy là phải cập bến bốn lần. Ba lần thì không đủ, vì sẽ có một nhóm mà thuyền không ghé, và chẳng có cây cầu nào dẫn vào nhóm ấy. Bản đồ chỉ có một thành phần gọi là **liên thông**: tất cả dính liền thành một mảnh, và cập bến một lần là xong.

Từ này dễ gây hiểu lầm. Nghe "liên thông", ta dễ nghĩ đến hai phòng có cửa mở thẳng sang nhau. Ở đây, hai bến cùng một thành phần khi có một đường đi nào đó nối chúng, dài bao nhiêu cũng được. A và C ở cùng một mảnh, dù giữa hai bến không có cây cầu nào.

## Bà Brennisk xây lại từ đầu

"Mười bến mà có bảy cây cầu," Oliver nói. "Thêm hai cây nữa là dính liền hết." Bà Brennisk không nói gì. Bà cầm bút chì xây lại các cây cầu trên giấy, cây nọ sau cây kia, đúng thứ tự ngày xưa người ta đã xây.

Lúc đầu chưa có cây cầu nào, mỗi bến tự làm một nhóm: mười nhóm. Rồi có cây cầu nối A với B. Hai nhóm nhập làm một, còn lại chín.

| Cầu mới | chưa có | AB | BC | CD | DA | EF | FG | HI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Số nhóm | 10 | 9 | 8 | 7 | 7 | 6 | 5 | 4 |

Đến DA thì con số đứng yên. Khi xây cây cầu này, A và D đã ở cùng một nhóm rồi, nhờ có B và C. Mấy người gác rất thích cây cầu ấy, vì nó khép thành vòng và đỡ phải đi quanh. Nhưng nó không nối thêm được ai với ai.

![Hình 4. Bản đồ sau khi có 0, 3, 4 và 7 cây cầu. Cây thứ tư khép thành một vòng, và số nhóm vẫn là bảy.](figs/04-vi.svg)

Ngoài hai chuyện ấy ra, không thể có chuyện nào khác. Cây cầu mới có hai đầu. Hoặc cả hai đầu nằm trong cùng một nhóm, và số nhóm giữ nguyên. Hoặc hai đầu nằm ở hai nhóm, và hai nhóm ấy nhập làm một. **Mỗi cây cầu mới làm số nhóm giảm đi một, hoặc giữ nguyên.**

Từ đó, chẳng cần nhìn bản đồ ta cũng biết được một con số. Mười bến, bảy cây cầu: bắt đầu từ mười nhóm, mỗi cây cầu bớt được nhiều nhất một nhóm, nên còn lại ít nhất $10-7=3$ nhóm. Thật ra có bốn, vì một trong bảy cây đã dùng để khép vòng. Với $n$ bến, $m$ cây cầu và $c$ nhóm:

$$c\ge n-m$$

Muốn mười bến dính liền thành một mảnh, số nhóm phải xuống từ mười đến một, nên cần ít nhất chín cây cầu. "Thế thì chín cây là được," Oliver nói, trong đầu đã xây xong hai cây còn thiếu.

"Người ta nói *ít nhất chín*," bà Brennisk bảo, "mà ai đang đói thì chỉ nghe thấy chữ *chín*." Bà vẽ một bản đồ có chín cây cầu, và đặt cả chín vào giữa năm bến đầu tiên.

![Hình 5. Mười bến, chín cây cầu, mà vẫn có sáu nhóm. Giữa năm bến có chỗ cho mười cây cầu.](figs/05-vi.svg)

Năm bến ấy cầu bắc chằng chịt, còn năm bến kia chẳng có cây nào. Thế là sáu nhóm. Dưới chín cây cầu thì chắc chắn thiếu. Có đúng chín cây thì còn tùy cầu đặt ở đâu. Công thức này chỉ báo được cho ta khi nào một bản đồ chắc chắn không liền một mảnh.

## Chín tiếng gọi trong sương mù

Đến trưa, ổ bánh cuối cùng đã trao xong, và trên đường về họ lạc lối. Bốn bề xám xịt. Bỗng có tiếng chuông ngay gần đó, và bà Brennisk biết mình đang ở đâu: giữa Chín Đảo. Chín Đảo không có bản đồ, vì những người gác ở đây cãi nhau mãi chưa xong xem mép giấy nào là phía trên. Mỗi đảo có một người gác, giữa hai đảo có nhiều nhất một cây cầu, và không cây nào dẫn ra ngoài. Trên thuyền còn một cái túi, trong có tờ báo mà cả chín người gác chuyền tay nhau đọc. Nếu bà cứ ném túi cho người gác nào gặp trước, thì có chắc tờ báo đi được khắp chín đảo không?

Bà khum tay quanh miệng, gọi vào sương: "Đảo ông có mấy cây cầu?" Từ chín phía vọng lại chín câu trả lời:

$$4,\ 5,\ 4,\ 4,\ 6,\ 4,\ 4,\ 5,\ 4$$

Chẳng ai xưng tên, cũng chẳng ai nói cầu nhà mình dẫn đi đâu. Theo Oliver, nghe xong chỉ biết được ai đang khản tiếng. Còn Alice nghĩ một lúc về con số bé nhất trong chín số ấy. Rồi cô cầm túi, ném lên cái cọc đầu tiên cô nhìn thấy.

Lý do là thế này. Lấy hai đảo bất kỳ trong chín đảo, gọi là X và Y. Nếu giữa hai đảo có cầu thì cứ việc đi sang. Nếu không có, thì cầu của X dẫn đến ít nhất bốn đảo khác, cầu của Y cũng thế. Trong những đảo ấy không có X, cũng không có Y. Thành ra đầu bên kia của tám cây cầu ấy đều phải nằm trên bảy đảo còn lại.

![Hình 6. Giữa X và Y không có cầu. Tám đầu cầu nằm trên bảy đảo, nên có một đảo nhận hai đầu cầu.](figs/06-vi.svg)

$$4+4=8>7$$

Hãy coi tám đầu cầu ấy là tám vị khách, và bảy đảo là bảy cái ghế: theo nguyên lý Dirichlet ở chương 4, có hai vị ngồi chung một ghế. Hai vị ấy không thể cùng là khách của X, vì các cây cầu của X dẫn đến những đảo khác nhau. Vậy một vị là khách của X, một vị là khách của Y, và đảo ấy là hàng xóm của cả hai. Từ X sang đảo ấy, rồi từ đảo ấy sang Y. **Hai đảo bất kỳ trong chín đảo cách nhau nhiều nhất hai cây cầu, dù bản đồ có hình thù ra sao.**

Nếu có mười đảo thì con số bốn không còn đủ. Chia mười đảo thành hai nhóm, mỗi nhóm năm đảo, và trong mỗi nhóm, hai đảo bất kỳ đều có cầu nối nhau. Mười người gác cũng đáp "bốn" cả mười, mà tờ báo thì mắc lại ở một nửa.

![Hình 7. Mười đảo, mỗi đảo bốn cây cầu, và hai mảnh. X có bốn hàng xóm, Y có bốn hàng xóm khác.](figs/07-vi.svg)

Ở đây, ngoài X và Y còn tám đảo, và tám vị khách ngồi vừa tám cái ghế. Nói chung, với $n$ đảo, chỉ cần mỗi đảo có ít nhất $\frac{n-1}2$ cây cầu, tức là nối với ít nhất một nửa số đảo còn lại. Khi ấy X và Y có cả thảy ít nhất $n-1$ vị khách, vì hai lần một nửa của $n-1$ là $n-1$, mà ghế thì chỉ có $n-2$. Với mười đảo, một nửa số đảo còn lại là bốn rưỡi. Không ai xây nửa cây cầu, nên mỗi đảo cần năm cây.

| Số đảo | Số đảo ngoài X và Y | Mỗi đảo cần | Vì sao đủ |
|---:|---:|---:|---|
| 5 | 3 | 2 | 2 + 2 lớn hơn 3 |
| 9 | 7 | 4 | 4 + 4 lớn hơn 7 |
| 10 | 8 | 5 | 5 + 5 lớn hơn 8 |

Nếu có người đáp con số nhỏ hơn thì bản đồ vẫn có thể liền một mảnh. Sáu đảo xếp thành một vòng thì mỗi đảo chỉ có hai cây cầu, trong khi quy tắc đòi ba, vậy mà cả vòng vẫn liền một mảnh. Đủ điều kiện thì quy tắc bảo đảm. Không đủ thì quy tắc không nói gì.

## Con đường đã đi

![Hình 8. Từ một lần sang thăm đến số lần cập bến, và hai cách biết được đôi điều khi không có bản đồ.](figs/08-vi.svg)

Alice viết bài thơ bằng cây bút chì ướt, trong khi bà Brennisk lắng tai nghe tiếng chuông của Đảo Đèn:

::: {.verse}
**Gọi nhau trong sương**

|     Sương che kín cả lối về,
| Chín người đáp lại, bốn bề vọng sang.
|     Ít thì cũng bốn cầu ngang,
| Bốn cầu, bốn đảo, rõ ràng khác nhau.
|     Hai ta nếu có chung cầu,
| Bước sang là gặp, chẳng lâu la gì.
|     Nếu không, cùng đếm thử đi:
| Tám người hàng xóm, chỗ thì bảy thôi.
|     Vậy là trùng một người rồi:
| Bạn chung của bạn và tôi đó mà.
|     Yên tâm ném báo, về nhà:
| Chín người lần lượt chuyền qua tay mình.
:::

Chiều tối thì sương tan. Trên Đảo Cá, giáo sư Abel vẫn đứng với chiếc cần câu. Ông đứng đó từ sáng, và chẳng câu được con nào. Vậy mà sáng hôm sau, khắp các đảo đều bàn tán chuyện ấy. Đảo nào nghe được tin đầu tiên, và đảo nào nghe sau cùng?

## Bí mật toán học

> Cho $G$ là đồ thị có $n$ đỉnh và $m$ cạnh. Từ đỉnh $u$ **đi đến được** đỉnh $v$ nếu có một đường đi từ $u$ đến $v$. Mỗi đỉnh đi đến được chính nó, đi đến được thì quay về được, và hai đường đi nối tiếp nhau thành một.
>
> Một **thành phần liên thông** gồm một đỉnh và mọi đỉnh đi đến được từ đỉnh ấy. Mỗi đỉnh thuộc đúng một thành phần. $G$ là **liên thông** nếu có đúng một thành phần.
>
> Thêm một cạnh thì số thành phần $c$ giảm đi $1$ hoặc giữ nguyên. Vì thế
>
> $$c\ge n-m,$$
>
> và đồ thị liên thông có ít nhất $n-1$ cạnh.
>
> **Nếu mỗi đỉnh có ít nhất $\frac{n-1}2$ đỉnh kề thì $G$ liên thông**, và hai đỉnh bất kỳ cách nhau nhiều nhất hai cạnh.

Cách đọc các ký hiệu: $n$ đếm số đảo, $m$ đếm số cây cầu, $c$ đếm số nhóm. Dấu $\ge$ đọc là "lớn hơn hoặc bằng". Hai đỉnh kề nhau là hai đỉnh có cạnh nối. Câu cuối cùng nói về đơn đồ thị như ở chương 9: giữa hai đỉnh có nhiều nhất một cạnh, và không cạnh nào nối một đỉnh với chính nó. Với công thức đầu tiên thì có thêm cạnh cũng không sao, vì mỗi cạnh vẫn chỉ làm $c$ giảm nhiều nhất $1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đi đến được | Ổ bánh chuyền tay từ người gác này sang người gác kia | Hỏi xem ai đến được với ai |
| Thành phần liên thông | Mỗi nhóm một lần cập bến | Chia bài toán thành những mảnh riêng |
| Liên thông | Cập bến một lần là xong | Biết chắc không bỏ sót ai |
| $c\ge n-m$ | Từ mười đi xuống, mỗi cây cầu một bậc | Nhận ra khi nào quá ít cầu |
| Cây cầu không bớt được nhóm nào | Vòng A, B, C, D | Đủ số cầu mà vẫn có thể chưa liền |
| Ít nhất một nửa số đảo còn lại | Tám vị khách, bảy cái ghế | Biết chắc mà không cần bản đồ |

## Thử nghĩ xem

1. Một vịnh có $12$ bến và $8$ cây cầu. Phải cập bến ít nhất bao nhiêu lần? Có thể phải nhiều hơn không?
2. Sáu đảo, đảo nào cũng đáp "hai". Alice có thể ném tờ báo lên đảo nào cũng được không?
3. Bà Brennisk phải xây thêm bao nhiêu cây cầu để mười bến đò dính liền thành một mảnh? Hãy kể ra vài cây.

::: {.answers}
**Lời giải.** 1. Ít nhất $12-8=4$ lần. Có thể phải nhiều hơn, nếu trong tám cây có những cây dùng để khép vòng. 2. Không. Sáu đảo có thể là hai vòng, mỗi vòng ba đảo, và tờ báo sẽ mắc lại trong một vòng. Một nửa của năm đảo còn lại là hai rưỡi, nên đảo nào cũng phải đáp ít nhất "ba" thì mới chắc. 3. Ba cây. Có bốn nhóm, mà mỗi cây cầu mới làm số nhóm giảm nhiều nhất một. Ví dụ D với E, G với H, I với J.
:::

## Ghi chú lịch sử

**Đếm các mảnh của một đồ thị bằng máy.** Konrad Zuse là một trong những người mở đường cho máy tính. Ông lắp chiếc máy tính đầu tiên của mình từ các thanh và tấm kim loại, ngay trong phòng khách nhà bố mẹ. Năm 1945, ông viết một luận án về ngôn ngữ dùng để ra lệnh cho máy tính. Chương trình hoàn chỉnh đầu tiên trong luận án đếm số thành phần của một đồ thị và ghi cho mỗi đỉnh số thứ tự của thành phần chứa đỉnh ấy. Ông trình bày từng bước trên một đồ thị nhiều mảnh có tám đỉnh, đúng là việc của Oliver ở các bến đò, chỉ thiếu hai bến. Cuối chiến tranh, nhà nước tan rã, ông không nộp được luận án, và mãi đến năm 1972 ngôn ngữ của ông mới được công bố. Chương trình ấy đi từ đỉnh này sang đỉnh kia theo cách nào, truyện sau sẽ kể.

*Nguồn: J. Erickson, "Algorithms", chương 8, ghi chú lịch sử về tìm kiếm theo chiều rộng.*
