---
title: Sáu môn thi, ít buổi sáng
form: 2
quote: "Xin giữ yên lặng. Trong này mọi người đang nghĩ. Nghĩ xong thì sơn mới được vào."
by: "Biển treo trên cửa phòng lớn"
---

Trên cửa nhà bác thợ sơn không có tên. Trước kia thì có, nhưng mùa xuân nào bác cũng sơn lại cánh cửa, mà bác thì gặp gì trước mặt là sơn nấy. Đến nay cái tên đã nằm dưới bốn mươi lớp sơn, và cả thị trấn trên những hòn đảo gọi bác là bác thợ sơn của các đảo. Còn hễ sơn nhỏ giọt thì người ta chỉ kịp kêu "Bác ơi!".

Thứ Sáu hôm ấy bác đứng ở cửa phòng lớn của trường học với năm thùng sơn, không có việc gì làm. Bác được thuê sơn lại căn phòng, nhưng từ thứ Hai phòng dành cho các kỳ thi. Có sáu môn, và tờ giấy dán trên cửa cho mỗi môn một buổi sáng riêng. Hễ trong phòng còn người thi thì không ai được mở nắp thùng sơn ở bên cạnh.

Alice, một cô bé hay vẽ bản đồ, và Oliver, bạn của cô, cũng đứng ở đó. Hai bạn trông hộ con mèo Euclid, vì giáo sư Abel, chủ của nó, quay về lấy kính. Bác thợ sơn chỉ vào tờ giấy. Phòng này rộng, bác bảo, hai môn thi cùng lúc cũng vừa, ba môn cũng vừa. Vậy có nhất thiết phải mất sáu buổi sáng không? Ít nhất là mấy buổi thì đủ?

![Hình 1. Bác thợ sơn với các thùng sơn trước phòng lớn. Tờ giấy trên cửa có sáu môn thi và sáu buổi sáng.](figs/01-vi.svg)

## Không ai ngồi được hai ghế

Oliver có ngay câu trả lời. Sáu môn, mỗi sáng hai môn, vậy là ba buổi sáng. Lấy sáu chia hai xong, cậu đã ngó quanh tìm câu hỏi khác.

Nhưng thi là việc của học trò. Một bạn thi cả Lý lẫn Hóa thì không thể thi cả hai vào sáng thứ Hai, vì như thế phải ngồi hai ghế một lúc. Hai môn có chung một học trò thì cần hai buổi sáng khác nhau. Alice sang văn phòng trường và mang về danh sách ai thi môn gì. Trong danh sách ấy chỉ một điều đáng kể: những môn nào có học trò chung.

| Môn thi | Có học trò chung với |
|---|---|
| Toán | cả năm môn kia |
| Lý | Toán, Hóa, Vẽ |
| Hóa | Toán, Lý, Sinh |
| Sinh | Toán, Hóa, Sử |
| Sử | Toán, Sinh, Vẽ |
| Vẽ | Toán, Sử, Lý |

Bác thợ sơn không thích bảng. Bác lấy một tấm ván, chấm cho mỗi môn một chấm, và hễ hai môn có học trò chung thì kẻ một đường giữa hai chấm. Đây là loại bản đồ mà ta đã gặp ở chương 9, gọi là **đồ thị**: chỉ có chấm và đường nối, ngoài ra không có gì khác. Chấm nằm chỗ nào, đường dài hay ngắn, đều không quan trọng. Bác có thể đặt môn Toán ra tận mép ván, hình sẽ xấu hơn, nhưng vẫn là đồ thị ấy.

![Hình 2. Sáu chấm cho sáu môn thi. Mỗi đường nối nghĩa là có ít nhất một học trò thi cả hai môn. Có mười đường.](figs/02-vi.svg)

## Mỗi buổi sáng một màu sơn

Rồi bác giở đúng nghề của mình ra: sơn. Bác cho mỗi buổi sáng một màu: thứ Hai đỏ, thứ Ba trắng, thứ Tư xanh, thứ Năm vàng, thứ Sáu hồng. Môn nào thi sáng thứ Hai thì chấm của môn ấy màu đỏ. Thế là một lịch thi trở thành một cách sơn các chấm, và chỉ phải giữ một quy tắc: hai chấm có đường nối thì không được cùng màu.

Cách sơn giữ đúng quy tắc này gọi là một cách **tô màu** đồ thị. Hai chấm đỏ là hai môn thi cùng một buổi sáng, nên giữa hai chấm đỏ không có đường nối, giữa hai chấm trắng cũng không. Hai chấm không có đường nối thì được phép cùng màu, nhưng không bắt buộc.

Bác thử trước với mấy bản đồ nhỏ ở mép ván. Với hình vuông, bác đi một vòng và sơn đỏ, đỏ, trắng, trắng. Thế là sai, vì hai chấm đầu tiên có đường nối. Đỏ, trắng, đỏ, trắng thì đúng.

![Hình 3. Những bản đồ nhỏ với số màu ít nhất. Đ là đỏ, T là trắng, X là xanh. Hình vuông ngoài cùng bên phải phạm quy tắc hai lần, ở hai đường kẻ đậm.](figs/03-vi.svg)

| Bản đồ | Số màu ít nhất | Vì sao không ít hơn được |
|---|---|---|
| Các chấm không có đường nối | $1$ | chấm đầu tiên cũng cần một màu |
| Hai chấm có đường nối | $2$ | hai đầu phải khác nhau |
| Ba chấm đôi một nối với nhau | $3$ | mỗi chấm nối với hai chấm kia |
| Hình vuông | $2$ | có đường nối, nên một màu không đủ |
| $n$ chấm đôi một nối với nhau | $n$ | không có hai chấm nào chung màu được |

Số màu ít nhất đủ để tô màu một đồ thị $G$ gọi là **sắc số** của đồ thị ấy. "Sắc" là màu. Người ta viết $\chi(G)$, đọc là "khi của G", vì $\chi$ là một chữ cái Hy Lạp tên là khi. Hình vuông có sắc số $2$, còn bốn chấm đôi một nối với nhau có sắc số $4$. Vậy câu hỏi của bác thợ sơn giờ có một dạng ngắn hơn. Sắc số của các môn thi là bao nhiêu?

## Bốn buổi sáng là đủ

Lý và Sinh không có đường nối, nên cả hai màu đỏ. Hóa và Sử cũng không, nên cả hai màu trắng. Vẽ nhận màu xanh. Còn lại Toán, có đường nối với tất cả, và Toán nhận màu vàng.

![Hình 4. Các môn thi với bốn màu. Không đường nào có cùng một chữ ở hai đầu.](figs/04-vi.svg)

| Buổi sáng | Màu | Môn thi |
|---|---|---|
| Thứ Hai | đỏ | Lý, Sinh |
| Thứ Ba | trắng | Hóa, Sử |
| Thứ Tư | xanh | Vẽ |
| Thứ Năm | vàng | Toán |

Bác lấy ngón tay cái dò lại cả mười đường, và thế là thứ Sáu thuộc về bác. Bác đã cầm sẵn chổi thì giáo sư Abel đi tới, kính đã nằm trên mũi.

"Còn ba buổi sáng thì sao?" ông hỏi.

"Tôi thử rồi," bác thợ sơn đáp. "Tôi chịu."

"Câu ấy cho tôi biết đôi điều về bác," giáo sư nói rất ôn tồn, "mà tôi thì muốn biết đôi điều về các môn thi."

## Vì sao không phải ba?

Ông hỏi đúng chỗ. Một lịch thi bốn buổi cho thấy bốn buổi là đủ. Lịch ấy không cho thấy ba buổi là thiếu, mà bác thợ sơn có chịu thua thì cũng chưa chứng tỏ được gì. Muốn vậy phải có một lý do đúng với mọi lịch thi, kể cả những lịch chưa ai thử xếp.

Alice tìm lý do ở chấm có nhiều đường nhất. Toán có đường nối với mọi môn khác, nên ai xếp lịch kiểu gì thì Toán cũng thi một mình một buổi. Còn lại hai buổi sáng cho năm môn kia. Năm môn trong hai buổi thì phải có một buổi từ ba môn trở lên.

Mà năm môn này đứng thành một vòng: Lý, Hóa, Sinh, Sử, Vẽ, rồi trở về Lý, môn nào cũng nối với môn kế tiếp. Có chọn được ba môn trong vòng mà không có hai môn nào đứng cạnh nhau không? Hãy đi dọc vòng, từ một chấm đã chọn đến chấm đã chọn tiếp theo. Ở giữa phải có ít nhất một chấm không chọn. Trên cả vòng, chuyện này xảy ra ba lần, nên cần ba chấm được chọn và ba chấm khác nữa, tất cả là sáu. Vòng chỉ có năm.

![Hình 5. Hai chấm trên vòng có thể tránh nhau. Thêm chấm thứ ba thì thế nào cũng có hai chấm cạnh nhau.](figs/05-vi.svg)

Vậy trong ba môn bất kỳ của vòng luôn có hai môn chung học trò, và ba buổi sáng là không đủ, với bác thợ sơn hay với ai cũng thế. Giờ thì hai điều đã rõ: bốn buổi thì được, ba buổi thì không thể. Phải có cả hai điều mới có được con số:

$$\chi(\text{các môn thi})=4$$

::: {.verse}
**Thứ Hai màu đỏ**

| Thứ Hai sơn màu đỏ,
| Lý ngồi chung với Sinh.
| Thứ Ba sơn màu trắng,
| Hóa, Sử ngồi lặng thinh.
|
| Thứ Tư xanh, Vẽ đến,
| Một mình phòng thênh thang.
| Thứ Năm, Toán một cõi,
| Cả buổi sáng màu vàng.
|
| Muốn bớt đi một buổi?
| Hai môn vướng nhau ngay:
| Có bạn ngồi hai ghế,
| Viết một bài mỗi tay.
:::

## Oliver đã chia cái gì

Còn con số ba của Oliver? Alice không muốn vứt đi. Toán thi một mình một buổi, còn trong năm môn của vòng thì không ba môn nào thi cùng nhau được, như ta vừa thấy. Vậy mỗi buổi sáng nhiều nhất là hai môn. Hai môn thì được, chẳng hạn Lý và Sinh. Với ba buổi sáng, xếp được nhiều nhất $3\cdot2=6$ môn, với hai buổi thì nhiều nhất $4$. Vậy sáu môn cần ít nhất $6:2=3$ buổi. Phép chia của Oliver không sai. Nó trả lời một câu hỏi khác: chắc chắn không thể xuống dưới con số nào.

Còn một phép thử nhanh thứ hai cũng thuộc loại này. Hãy tìm những chấm **đôi một nối với nhau**, nghĩa là lấy hai chấm nào trong nhóm cũng có đường nối. Toán, Lý và Hóa là ba chấm như thế, nên riêng ba môn này đã cần ba màu. Ở đây không có nhóm bốn chấm nào như thế. Nhóm bốn chấm phải chứa ba môn của vòng, đôi một nối với nhau. Nhưng trong vòng, mỗi môn chỉ nối với hai môn đứng cạnh, mà hai môn ấy lại không nối với nhau.

![Hình 6. Hai phép thử nhanh. Bên trái là ba chấm đôi một nối với nhau. Bên phải là hai chấm không có đường nối, và không nhóm nào đông hơn mà không có đường nối.](figs/06-vi.svg)

Cả hai phép thử đều nói "ít nhất là ba", mà sự thật là bốn. Những phép thử như vậy thường có ích, vì chỉ mất một phút. Giả sử có ai tìm ra một lịch ba buổi, thì phép thử đã cho thấy lịch ấy là tốt nhất. Ở đây còn một khoảng hở, và Alice phải suy nghĩ về cái vòng mới lấp được.

Tấm ván của bác thợ sơn không chỉ dùng cho trường học. Hai đài phát thanh mà ở cùng một nơi đều nghe được thì không được phát trên cùng một tần số. Hãy chấm mỗi đài một chấm, kẻ mỗi cặp như thế một đường, và màu sơn chính là tần số.

## Con đường đã đi

![Hình 7. Từ tờ giấy trên cửa đến con số bốn.](figs/07-vi.svg)

Thứ Sáu tuần sau, phòng lớn có lớp sơn đầu tiên. Buổi chiều bác thợ sơn nhận được một lá thư của tòa thị chính, và bác đọc đến hai lần. Tất cả nhà cửa trong thị trấn phải sơn lại, mỗi đảo một màu, và hai đảo có cầu nối với nhau thì phải hai màu khác nhau. Số là trong sương mù có người đi qua cầu mà không biết, rồi ngồi ăn tối nhầm nhà.

Bác nhìn năm thùng sơn của mình. Chẳng ai đưa cho bác tấm bản đồ của cả thị trấn, mà bác cũng không muốn ngồi đợi. Nếu cứ bắt đầu, ở đảo nào cũng được, và lần nào cũng lấy thùng đầu tiên còn được phép dùng, thì chuyện gì sẽ xảy ra?

## Bí mật toán học

> **Tô màu:** cho đồ thị $G$ với tập đỉnh $V$ hữu hạn (đỉnh là các chấm, cạnh là các đường nối). Một cách tô bằng $k$ màu cho mỗi đỉnh $v$ một trong các màu $1,\dots,k$, viết là $c(v)$, sao cho $c(u)\ne c(v)$ mỗi khi $u$ và $v$ có cạnh nối. Không nhất thiết phải dùng hết $k$ màu.
>
> **Sắc số:** $\chi(G)$ là số $k$ nhỏ nhất để có một cách tô bằng $k$ màu. Muốn chứng minh $\chi(G)=k$ thì cần một cách tô bằng $k$ màu và một lý do vì sao $k-1$ màu không đủ.
>
> **Các trường hợp nhỏ:** đồ thị có ít nhất một đỉnh và không có cạnh nào thì $\chi=1$. Đồ thị có cạnh thì $\chi\ge2$. Nếu $n$ đỉnh đôi một nối với nhau thì đó là đồ thị đầy đủ $K_n$, và $\chi(K_n)=n$.
>
> **Hai chặn dưới:** gọi $\omega(G)$ là số đỉnh của một nhóm lớn nhất gồm các đỉnh đôi một nối với nhau, và $\alpha(G)$ là số đỉnh của một nhóm lớn nhất không có cạnh nào. Nếu $G$ có $n\ge1$ đỉnh thì
>
> $$\chi(G)\ge\omega(G),\qquad \chi(G)\ge\frac{n}{\alpha(G)}$$

Các ký hiệu $\omega$ và $\alpha$ là hai chữ cái Hy Lạp ômêga và anpha. Chặn thứ nhất đúng vì các đỉnh đôi một nối với nhau thì phải khác màu nhau. Với chặn thứ hai, mỗi màu có nhiều nhất $\alpha$ đỉnh, nên $k$ màu có nhiều nhất $k\alpha$ đỉnh, và $n\le k\alpha$. Với các môn thi thì $\omega=3$, $n=6$, $\alpha=2$, và cả hai chặn đều là $3$. Khoảng hở có thể lớn hơn nhiều. Có những đồ thị không có ba đỉnh nào đôi một nối với nhau mà vẫn cần bao nhiêu màu tùy ý. Điều này ở đây ta tạm tin. Nếu bỏ bớt đỉnh và cạnh của một đồ thị thì $\chi$ không bao giờ lớn lên, vì cách tô cũ vẫn giữ đúng quy tắc.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đường nối | Một học trò và hai chiếc ghế | Nói rõ hai thứ nào phải tách nhau |
| Tô màu | Mỗi buổi sáng một màu sơn | Biến một lịch thành một bức hình |
| $\chi(G)$ | Ít thùng sơn nhất | Hỏi về lịch tốt nhất |
| $\omega(G)$ | Ba môn thi đôi một nối với nhau | Một chặn dưới nhanh |
| $n/\alpha(G)$ | Phép chia của Oliver | Một chặn dưới khác |
| "Bốn, và không thể ba" | Một lịch thi, và một lý do | Chứng minh một lịch là tốt nhất |

## Thử nghĩ xem

1. Môn thứ bảy là Địa, có học trò chung với Toán và với Vẽ, ngoài ra không chung với môn nào. Có cần buổi sáng thứ năm không?
2. Người duy nhất thi cả Toán lẫn Lý bỏ môn Lý, nên mất đi một đường nối. Bây giờ cần mấy buổi sáng?
3. Sáu môn đứng thành một vòng, và Toán có đường nối với cả sáu. Bảy môn này cần mấy buổi sáng?

::: {.answers}
**Lời giải.** 1. Không. Có thể thi Địa sáng thứ Hai cùng Lý và Sinh, vì Địa không có đường nối với hai môn ấy. Ít hơn bốn thì vẫn không được, vì sáu môn cũ vẫn còn nguyên. 2. Ba. Thứ Hai thi Toán và Lý, thứ Ba thi Hóa và Sử, thứ Tư thi Sinh và Vẽ. Hai buổi thì quá ít, vì Toán, Hóa và Sinh đôi một nối với nhau. 3. Ba. Dọc vòng sáu môn, trắng và xanh thay phiên nhau, còn Toán màu đỏ. Toán và hai môn cạnh nhau đôi một nối với nhau, nên hai buổi là quá ít. Vòng sáu dễ hơn vòng năm.
:::

## Ghi chú lịch sử

**Một chặn trên có chữ "lịch" trong tên bài.** Tháng 1 năm 1967, tạp chí *The Computer Journal* in hai trang của D. J. A. Welsh và M. B. Powell. Tên bài có nghĩa là "Một chặn trên cho sắc số của đồ thị và ứng dụng vào các bài toán xếp lịch". Vậy dùng màu để xếp lịch thi là chuyện đã có từ lâu. Điều bác thử làm ở truyện sau, sơn từng chấm một theo một thứ tự tốt, chính là đề tài của hai tác giả.

*Nguồn: D. J. A. Welsh và M. B. Powell, "An upper bound for the chromatic number of a graph and its application to timetabling problems", The Computer Journal 10, 1967, trang 85-86 (bản ghi ở Crossref).*

**Khi phép thử nhanh nói đúng sự thật.** Với một số đồ thị, nhóm lớn nhất gồm các đỉnh đôi một nối với nhau cho đúng sắc số, và điều ấy vẫn đúng nếu bỏ bớt đỉnh, bỏ đỉnh nào cũng được. Claude Berge gọi chúng là đồ thị hoàn hảo, và năm 1961 ông đoán đó là những đồ thị nào: vòng lẻ nào từ năm đỉnh trở lên cũng phải có một cạnh nối tắt ngang qua vòng. Đồ thị gồm những cạnh còn thiếu, trong đó hai đỉnh nối với nhau đúng khi ở đồ thị đầu chúng không nối, cũng phải như thế. Suốt khoảng bốn mươi năm không ai chứng minh được. Maria Chudnovsky lớn lên ở Haifa, viết luận án tiến sĩ ở Princeton, và ở đó bà cùng Neil Robertson, Paul Seymour và Robin Thomas làm bài toán này. Họ công bố chứng minh vào tháng 5 năm 2002, một tháng trước khi Berge mất. Bản in dài 179 trang.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Maria Chudnovsky", MacTutor.*
