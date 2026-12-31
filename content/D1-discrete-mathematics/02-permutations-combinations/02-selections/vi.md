---
title: Đội chèo không kể thứ tự
form: 2
quote: "Chúng tôi vừa làm quen với nhau hai mươi tư lần. Tôi tin giờ thì chúng tôi thân nhau rồi."
by: "Bác thợ bánh, sau một buổi sáng ngồi thuyền"
---

Ở bến thuyền dưới chân tháp, mười người đứng xếp hàng, mũ mỗi người mang một con số, và trước mặt họ là một chiếc thuyền có bốn chỗ ngồi. Vài hôm nữa là đến cuộc đua. Ông Fendrisk muốn tìm ra đội chèo giỏi nhất trong mười người này, và ông quyết định cho mỗi đội chèo thử một lượt. Mỗi lượt mất mười phút. Ông đứng trên đỉnh tháp, tay cầm danh sách, và hét các con số xuống bến.

Ông tính y như tính số tín hiệu cờ. Tên thứ nhất có mười người để chọn, tên thứ hai còn chín, tên thứ ba còn tám, tên thứ tư còn bảy. Vậy có

$$10\cdot9\cdot8\cdot7=5040$$

danh sách, tức là 35 ngày chèo thuyền, kể cả ban đêm. Leo lên leo xuống thuyền thì mất thời gian, nên ông định bao giờ bốn người trong thuyền ngồi đủ mọi thứ tự rồi mới gọi mũ khác. Ông bắt đầu với bốn chiếc mũ 2, 5, 7, 9. Theo đúng thứ tự ấy, đó là bác thợ bánh, bác hoa tiêu, Edmund và Oliver.

| Lượt | Ông Fendrisk hét | Ai ngồi trong thuyền |
|---|---|---|
| 1 | "HAI, NĂM, BẢY, CHÍN!" | bác thợ bánh, bác hoa tiêu, Edmund, Oliver |
| 2 | "HAI, NĂM, CHÍN, BẢY!" | bác thợ bánh, bác hoa tiêu, Edmund, Oliver |
| 3 | "HAI, BẢY, NĂM, CHÍN!" | bác thợ bánh, bác hoa tiêu, Edmund, Oliver |
| 4 đến 23 | hai mươi thứ tự khác của bốn số ấy | bác thợ bánh, bác hoa tiêu, Edmund, Oliver |
| 24 | "CHÍN, BẢY, NĂM, HAI!" | bác thợ bánh, bác hoa tiêu, Edmund, Oliver |

![Hình 1. Mười chiếc mũ ở bến thuyền. Cả buổi sáng ông Fendrisk chỉ gọi đúng bốn chiếc.](figs/01-vi.svg)

Tám giờ sáng, họ chèo ra lần đầu. Giữa trưa, họ quay về lần cuối. Suốt thời gian ấy họ chẳng làm gì khác ngoài đổi chỗ cho nhau, còn sáu người kia ngồi ăn hết phần bánh mì mang theo. Ông Fendrisk chỉ nhìn danh sách mà không hề nhìn xuống thuyền. Ông hài lòng ghi vào sổ rằng đã thử xong hai mươi tư đội.

::: {.verse}
**Từ tám giờ đến trưa**

| Tám giờ bác thợ dẫn đầu,
| Chín giờ bác xuống phía sau mà ngồi.
| Hai mươi tư lượt chèo rồi,
| Trong thuyền vẫn bốn con người ấy thôi.
:::

## Thế nào là một đội?

Alice ngồi trên bến từ sáng và chỉ đếm mặt người. Cô hỏi: một đội là gì? Là một danh sách tên, hay là chính bốn con người ấy?

Ở mục 2.1, mỗi tín hiệu là một danh sách, và đỏ trên xanh khác với xanh trên đỏ. Còn với đội chèo, ông Fendrisk không bận tâm ai ngồi chỗ nào. Ông chỉ muốn biết ai đi cùng ai, chỗ ngồi thì bốn người tự thu xếp. Vì thế hai đội có cùng những người ấy là cùng một đội. Cách chọn không kể thứ tự như vậy gọi là một **tổ hợp chập $k$ của $n$**: nó gồm $k$ thứ khác nhau lấy từ $n$ thứ cho trước, và chỉ cần biết trong đó có những gì. Số tổ hợp ấy được viết là

$$\binom{n}{k}$$

đọc là "tổ hợp chập $k$ của $n$". Sách giáo khoa thường viết số này là $C_n^k$. Cả ký hiệu ấy chỉ là một con số. Đó không phải là phân số $\frac nk$, nên giữa $n$ và $k$ không có vạch ngang. Câu hỏi của ngày hôm nay là $\binom{10}4$ bằng bao nhiêu.

## Đếm thừa rồi chia

Cứ lấy một bến nhỏ chỉ có bốn người và một chiếc thuyền hai chỗ, ta sẽ thấy danh sách và đội liên quan với nhau ra sao. Có $4\cdot3=12$ danh sách. Đội nào cũng nằm trong hai danh sách, mỗi thứ tự một lần, nên có 6 đội.

![Hình 2. Bốn người, hai chỗ ngồi. Mười hai danh sách nằm thành sáu chồng, mỗi chồng là một đội.](figs/02-vi.svg)

Với mười người, việc phải làm vẫn thế, chỉ có chồng giấy là cao hơn. Alice viết mỗi danh sách trong số 5040 danh sách lên một tờ giấy, hay ít ra là cô tưởng tượng mình viết. Hai tờ ghi cùng bốn người thì đặt vào cùng một chồng. Mỗi chồng cao bao nhiêu? Các tờ trong một chồng là mọi thứ tự của bốn người ấy. Tên thứ nhất có bốn người để chọn, rồi còn ba, còn hai, còn một, vậy là $4!=24$ tờ. Chồng nào cũng thế, dù trên đó ghi bốn người nào.

![Hình 3. Chồng giấy của đội 2, 5, 7, 9. Chồng này có 24 tờ, và sáng hôm ấy ông Fendrisk đã cho chèo hết đúng một chồng.](figs/03-vi.svg)

Thế là 5040 tờ giấy nằm gọn thành những chồng 24 tờ, không thừa tờ nào, và số chồng là

$$\binom{10}4=\frac{5040}{24}=210$$

Đó là số đội. Mỗi đội mười phút thì thử hết trong 35 giờ, chứ không phải 35 ngày.

Chia được như vậy chỉ vì một lẽ: đội nào cũng bị đếm số lần như nhau. Nếu có chồng 24 tờ mà lại có chồng 12 tờ thì chia cho 24 sẽ ra số sai. "Đếm có thứ tự trước, rồi hỏi mỗi thứ đã bị đếm mấy lần" là một cách làm tốt, nhưng vế sau không phải hỏi cho có. Lần nào cũng phải trả lời.

Với $k$ người trong $n$ người, lý lẽ không có gì thay đổi. Có $n^{\underline k}$ danh sách, và mỗi tổ hợp nằm trong $k!$ danh sách. Vậy

$$\binom nk=\frac{n^{\underline k}}{k!}=\frac{n!}{k!\,(n-k)!}\qquad(0\le k\le n)$$

Dạng thứ hai có được nhờ mục 2.1: ở đó $n^{\underline k}$ bằng $n!$ chia cho $(n-k)!$. Còn nếu thuyền nhiều chỗ hơn số người thì không lập được đội nào, và $\binom nk=0$.

## Ai ở lại trên bến?

Bốn người ngồi trong thuyền thì sáu người đứng trên bến. Đổi người chèo cũng là đổi người ở lại, và ngược lại. Vì vậy chọn sáu người có bao nhiêu cách thì chọn bốn người cũng có bấy nhiêu cách:

$$\binom{10}4=\binom{10}6,\qquad\binom nk=\binom n{n-k}$$

Nhờ thế ta còn đỡ được công tính toán. Viết thành phân số, $\binom{10}7$ có bảy thừa số ở trên vạch và bảy thừa số ở dưới. Chọn ba người ở lại thì nhẹ hơn: $\frac{10\cdot9\cdot8}{3\cdot2\cdot1}=120$.

![Hình 4. Số đội ứng với mỗi cỡ thuyền, khi có mười người. Nửa bên trái là ảnh trong gương của nửa bên phải.](figs/04-vi.svg)

Ở hai đầu bức hình đều là số 1. Cả mười người cùng chèo thì chỉ có một cách. Không ai chèo thì cũng chỉ có một cách: chiếc thuyền nằm yên ở bến, ai cũng trông thấy. Vậy $\binom{10}{10}=\binom{10}0=1$. Công thức cũng cho kết quả ấy, vì $0!=1$.

::: {.verse}
**Người ở lại**

| Bốn người đã bước xuống thuyền,
| Sáu người còn lại đứng yên trên bờ.
| Chọn ra sáu kẻ đứng chờ,
| Bốn tay chèo, chẳng phải ngờ, biết ngay.
:::

Bây giờ mỗi đội có thêm một đội trưởng, là một trong bốn người của đội. Có bao nhiêu đội kèm đội trưởng? Alice chọn đội trước. Oliver chọn đội trưởng trước.

| Người đếm | Chọn lần đầu | Chọn lần sau | Kết quả |
|---|---|---|---|
| Alice | một trong 210 đội | một trong 4 người của đội làm đội trưởng | $210\cdot4=840$ |
| Oliver | một trong 10 người làm đội trưởng | thêm 3 người trong 9 người kia, có $\frac{9\cdot8\cdot7}{3\cdot2\cdot1}=84$ cách | $10\cdot84=840$ |

Hai người đếm cùng một thứ là những đội có đội trưởng, nên hai kết quả buộc phải bằng nhau. Đếm một thứ bằng hai cách là phép thử rất tốt cho một con số. Cách này đúng với mọi $n$ và mọi $k\ge1$. Nếu chọn đội trước, ta có $\binom nk$ đội, và đội nào cũng có $k$ người làm đội trưởng được. Nếu chọn đội trưởng trước, ta có $n$ người để chọn, rồi chọn thêm $k-1$ người trong $n-1$ người kia. Vậy

$$\binom nk\cdot k=n\cdot\binom{n-1}{k-1}$$

## Đường đi cũng là một đội

Cuộc đua diễn ra giữa một vùng thả đầy phao. Thuyền xuất phát từ bến và đi mười chặng. Mỗi chặng đưa thuyền từ một chiếc phao đến phao kế bên, hoặc về phía đông, hoặc về phía bắc. Đến cuối, thuyền phải tới ngọn hải đăng, tính từ bến là sáu chặng về phía đông và bốn chặng về phía bắc. Trong toán học, một hành trình như thế gọi là **đường đi trên lưới**. Có bao nhiêu đường đi?

Oliver, quần áo còn ướt sũng, định vẽ ra cho hết. Alice thì viết số thứ tự của mười chặng thành một dòng, từ 1 đến 10. Chỉ cần biết thuyền đi về phía bắc ở bốn chặng nào là biết cả đường đi, vì ở sáu chặng còn lại thuyền đi về phía đông. Vậy là chọn bốn số trong mười số. Mười chiếc mũ trên bến cũng mang đúng mười số ấy, cho nên mỗi đội bốn người có một đường đi của riêng mình: gặp chặng nào mang số mũ của đội thì đi về phía bắc.

![Hình 5. Đường đi của đội 2, 5, 7, 9. Thuyền đi về phía bắc ở các chặng 2, 5, 7 và 9.](figs/05-vi.svg)

Hai đội khác nhau có hai đường đi khác nhau, và đường đi nào cũng thuộc về một đội. Vậy có đúng $\binom{10}4=210$ đường đi, và không ai phải vẽ chúng ra.

Còn một cách thứ hai để tìm con số này, chỉ dùng những phép cộng nhỏ. Bên mỗi chiếc phao, ta ghi số đường đi từ bến đến đó. Dọc theo hai mép lưới, con số luôn là 1, vì chỉ có thể đi thẳng một mạch. Mọi phao khác đều được tới từ phao bên trái hoặc từ phao bên dưới. Mỗi đường đi đến đó kết thúc theo một trong hai cách ấy, không thể theo cả hai, nên ta cộng hai con số lại.

![Hình 6. Bên mỗi chiếc phao là số đường đi dẫn tới đó. Số ấy bằng số bên trái cộng với số bên dưới.](figs/06-vi.svg)

Đến ngọn hải đăng, ta được $126+84=210$. Vẫn là con số lúc trước. Chương 3 sẽ kể thêm về bảng số này.

## Con đường đã đi

![Hình 7. Từ danh sách đến đội chèo, rồi từ đội chèo đến đường đi.](figs/07-vi.svg)

Có 210 đội, vì 5040 danh sách nằm thành những chồng bằng nhau, mỗi chồng 24 tờ. Cũng con số ấy đếm được các nhóm sáu người ở lại và các đường đi của cuộc đua.

Cuối cùng ông Fendrisk cũng cho thử hết các đội, mất 35 giờ. Đội nhanh nhất trong 210 đội là đội của bác thợ bánh, bác hoa tiêu, Edmund và Oliver. Chẳng ai ngạc nhiên, vì các đội kia mới chèo một lượt, còn đội này đã chèo 24 lượt.

Trên bến không ai lẫn với ai được, vì mũ mỗi người mang một con số. Còn trên chiếc bàn trong tháp có một túi giấy đựng phần thưởng cho mấy đứa trẻ mang cờ: bảy viên kẹo cùng một loại. Làm sao đếm được số cách chia những thứ mà không ai phân biệt nổi cái này với cái kia?

## Bí mật toán học

> **Tổ hợp.** Một tổ hợp chập $k$ của $n$ thứ là một cách chọn $k$ thứ khác nhau trong $n$ thứ ấy, không kể thứ tự. Với $0\le k\le n$, số tổ hợp là
>
> $$\binom nk=\frac{n^{\underline k}}{k!}=\frac{n!}{k!\,(n-k)!}$$
>
> Với $k>n$, số ấy bằng $0$. Chọn người đi cũng là chọn người ở lại:
>
> $$\binom nk=\binom n{n-k}$$

*Cách đọc các ký hiệu.* $\binom nk$ đọc là "tổ hợp chập $k$ của $n$". $n^{\underline k}=n\,(n-1)\cdots(n-k+1)$ là số danh sách, tức là số chỉnh hợp, có kể thứ tự. $k!=k\,(k-1)\cdots2\cdot1$ là số cách xếp thứ tự $k$ thứ, và $0!=1$.

*Vì sao đúng.* Trước hết ta đếm các danh sách. Những danh sách có cùng $k$ thứ làm thành một chồng, và chồng nào cũng có $k!$ danh sách. Vì các chồng bằng nhau, số chồng bằng số danh sách chia cho $k!$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổ hợp | Bốn chiếc mũ trong thuyền, không ai hỏi chỗ ngồi | Lập đội, chia bài, các con số xổ số |
| Đếm có thứ tự, rồi chia | Chồng 24 tờ giấy của một đội | Mọi trường hợp mà thứ nào cũng bị đếm số lần như nhau |
| Người đi, người ở | Bốn người trong thuyền, sáu người trên bến | Đổi một lựa chọn lớn thành lựa chọn nhỏ |
| Đếm bằng hai cách | Chọn đội trưởng cho đội, hay chọn đội cho đội trưởng | Thử lại một con số và tìm ra công thức mới |
| Đường đi giữa các phao | Về phía bắc ở các chặng 2, 5, 7 và 9 | Phố xá dạng ô vuông, những kết quả tính dần từng bước |

## Thử nghĩ xem

1. Mười người gặp nhau ở bến, ai cũng bắt tay mỗi người khác một lần. Có bao nhiêu cái bắt tay? Vì sao $10\cdot9$ không phải là đáp số?
2. Trong 210 đội, bao nhiêu đội có bác thợ bánh, bao nhiêu đội không có? Hãy tìm riêng từng con số, rồi cộng lại để thử.
3. Một chiếc phao nằm cách bến ba chặng về phía đông và hai chặng về phía bắc. Trong 210 đường đi, bao nhiêu đường đi qua phao ấy?

::: {.answers}
**Lời giải.** 1. Mỗi cái bắt tay là một cách chọn hai người, nên có $\binom{10}2=\frac{10\cdot9}2=45$ cái. Trong $10\cdot9$, mỗi cái bắt tay bị đếm hai lần, mỗi người trong cặp một lần. 2. Nếu có bác thợ bánh, ta chọn thêm ba người trong chín người kia, được $\binom93=84$ đội. Nếu không có bác, cả bốn người đều lấy từ chín người kia, được $\binom94=\frac{9\cdot8\cdot7\cdot6}{24}=126$ đội. Tổng là $84+126=210$. 3. Theo hình 6, có 10 đường đi đến phao này. Từ đó còn ba chặng về phía đông và hai chặng về phía bắc, lại là $\binom52=10$. Nửa đầu nào cũng ghép được với nửa sau nào, nên có $10\cdot10=100$ đường đi.
:::

## Ghi chú lịch sử

**Thứ nước thơm bị đếm bốn lần.** Trong sách "Brihat Samhita", học giả Ấn Độ Varahamihira chỉ cách pha hương liệu. Người ta chọn bốn chất bất kỳ trong mười sáu chất rồi pha theo một, hai, ba và bốn phần. Sách đếm được 1820 bộ bốn chất, đúng bằng $\binom{16}4$, và cho mỗi bộ 96 cách pha. Năm 1884, dịch giả N. Chidambaram Iyer ghi bên cạnh rằng chỉ có 24 cách. Mỗi cách pha cho biết chất nào lấy một phần, chất nào hai, chất nào ba và chất nào bốn, vậy có $4!=24$ cách. Tác giả đã lập một danh sách 24 cách như thế cho mỗi chất đứng đầu. Cả bốn danh sách đều gồm những cách pha như nhau, nên mỗi cách bị đếm bốn lần. Iyer cho rằng hẳn tác giả lúc ấy đã "ngủ gật đôi chút".

*Nguồn: The Brihat Samhita of Varaha Mihira, bản dịch của N. Chidambaram Iyer, 1884, chương 77 về cách pha hương liệu, wisdomlib.org.*

**Thành phố có 5040 công dân.** Trong đối thoại "Luật pháp" của Plato, người ta dự tính lập một thành phố mới, và số công dân được định sẵn là 5040. Lý do nêu ra ở đó là con số này có năm mươi chín ước, không kể chính nó, trong đó có mọi số từ một đến mười, rất tiện khi chia đất hay chia người thành nhóm. Số danh sách trên giấy của ông Fendrisk cũng là số ấy: $10\cdot9\cdot8\cdot7=7!=5040$. Tích của nhiều thừa số liên tiếp thì có nhiều ước.

*Nguồn: Plato, Laws, quyển V, bản dịch tiếng Anh của Benjamin Jowett, Project Gutenberg, sách số 1750.*
