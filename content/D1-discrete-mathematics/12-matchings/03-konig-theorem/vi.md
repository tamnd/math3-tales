---
title: Bao nhiêu cặp, bấy nhiêu lính gác
form: 2
quote: "Tôi gác anh, anh gác tôi, thế thì ai trông nồi súp?"
by: "Người lính gác ở hàng thứ hai"
---

Đặt may thừa một chiếc tạp dề cũng được, nhưng rồi phải có người giải thích. Trưa thứ Tư bác thư ký phải biết cần bao nhiêu tạp dề cho việc rửa bát. Bác biết chắc là ít hơn bảy, nhưng trong một tờ đơn đặt hàng thì bác không ưa hai chữ "ít hơn".

Trong danh sách có bảy người và bảy việc. Cô bé Alice lại ghim các tấm thẻ lên bảng.

![Hình 1. Danh sách rửa bát. Bốn người trong khung chỉ biết có hai việc.](figs/01-vi.svg)

Anh đưa thư, bác thợ cạo, cô giáo và ông chủ quán gộp lại chỉ biết rửa đĩa và rửa thìa. Vậy trong bốn người ấy có ít nhất hai người phải ngồi không. Điều đó chắc chắn, chẳng cần tìm tòi gì: nhiều nhất $7-2=5$ người có việc. Nhưng có thật là được đến năm không? Biết đâu dọc đường còn vướng chuyện khác, và rốt cuộc chỉ được bốn cặp.

## Thiếu bao nhiêu?

Oliver đã biết cách xem các nhóm. Hôm qua cậu chỉ nói "thiếu" hay "không thiếu". Hôm nay cậu ghi hẳn ra thiếu *mấy việc*, tức là lấy số người trong nhóm trừ đi số việc mà cả nhóm biết. Riêng bác thợ bánh biết bốn việc, nên ta được $1-4=-3$. Thế nghĩa là bác dư ba việc. Còn nhóm không có ai thì chẳng thiếu gì, nên số lớn nhất không bao giờ dưới $0$.

| Nhóm | Số người | Số việc cả nhóm biết | Thiếu |
| --- | --- | --- | --- |
| anh đưa thư | 1 | 1 | 0 |
| anh đưa thư, bác thợ cạo, cô giáo | 3 | 2 | 1 |
| ba người ấy và ông chủ quán | 4 | 2 | 2 |
| bốn người ấy và chị thợ may | 5 | 4 | 1 |
| cả bảy người | 7 | 7 | 0 |

Cậu xem hết $2^7-1=127$ nhóm, mất đến mười giờ sáng. Số $2$ xuất hiện đúng một lần, ở bốn người trong khung, và không có số nào lớn hơn. Nhóm thiếu nhiều nhất là thiếu hai việc.

Oliver lo rằng chỗ thiếu của các nhóm khác nhau có thể cộng dồn lại. Alice thì cho rằng chỉ riêng nhóm thiếu nhiều nhất đã nói lên tất cả. Nhưng đó mới là cảm giác, mà bác thư ký không thể ghi cảm giác vào đơn đặt hàng.

## Hai việc bằng giấy

"Cháu cần một việc mà ai cũng làm được," Alice nói.

Trong danh sách không có việc nào như thế, nên cô bịa ra một việc. Cô viết *khen súp ngon* lên một tấm thẻ rồi ghim vào bên phải. Khen súp thì ai chẳng khen được. Vì vậy từ mỗi người trong bảy người cô căng một dải ruy băng sang thẻ ấy. Rồi cô làm tấm thẻ thứ hai, *ăn nốt bánh*, và dùng thêm bảy dải ruy băng nữa.

Các con số của Oliver thay đổi ra sao? Bây giờ nhóm nào cũng biết nhiều hơn trước hai việc. Lúc trước không nhóm nào thiếu quá hai việc. Vậy bây giờ *không còn nhóm nào thiếu*, bốn người trong khung cũng không, mà nhóm nào khác cũng không. Với danh sách kiểu ấy thì từ hôm thứ Ba mọi người đã biết hết rồi: không nhóm nào thiếu thì ai cũng có việc. Bây giờ có chín việc cho bảy người, nhưng như thế chỉ có nghĩa là hai việc sẽ nằm lại trên bảng.

Vậy phải có một cách chia cho cả bảy người, và chẳng mấy chốc nó đã ở trên bảng. Bác thợ cạo khen súp ngon, còn ông chủ quán ăn nốt bánh.

![Hình 2. Hai việc bịa ra mà ai cũng làm được. Những nét đứt ngắn nhắc ta điều ấy. Bây giờ cả bảy người đều có việc.](figs/02-vi.svg)

Rồi Alice gỡ hai việc bằng giấy xuống. Bác thợ cạo và ông chủ quán cũng ra theo, vì trong một cách chia thì mỗi việc chỉ thuộc về một người. Năm cặp kia vẫn ở nguyên chỗ, và đó là những cặp thật, với đĩa thật.

Sao cô không bịa ra một việc thôi? Vì khi ấy bốn người trong khung biết ba việc, và vẫn thiếu. Còn bịa ba việc thì không cần. Có hai việc giấy là đâu vào đấy, và khi gỡ giấy xuống thì nhiều nhất hai người mất việc. Vậy riêng nhóm thiếu nhiều nhất quả đã nói lên tất cả. Nhóm ấy thiếu hai việc thì có hai người bị thừa ra, và trong cách chia tốt nhất thì không thừa quá hai người.

::: {.verse}
**Việc bằng giấy**

| Tìm hoài chẳng có việc chi,
| Ta đem giấy viết việc gì dễ thôi:
| Khen nồi súp nóng vừa sôi,
| Khen sao cho khéo, mọi người đều tin.
| Mai kia gỡ giấy, đừng phiền,
| Thì khen cái bánh đặt liền cạnh bên.
:::

## Lính gác ngồi vào chỗ

"Năm tạp dề," bác thư ký viết. Nhưng bác còn phải ghi vì sao không thể là sáu, mà từ hôm thứ Hai bác đã đem lòng mến lính gác. Mỗi người lính ngồi ở một tấm thẻ và trông mọi dải ruy băng có đầu ở đó. Nếu năm người lính trông được mọi dải thì không thể có quá năm cặp, vì mỗi cặp cần một người lính riêng.

Hôm thứ Hai Alice phải nhìn mãi mới tìm ra chỗ cho lính gác. Hôm nay khỏi phải tìm, vì nhóm thiếu nhiều nhất chỉ chỗ cho cô. Người nào *không* ở trong khung thì cô xếp một người lính, tức là ở chị thợ may, bác thợ dệt và bác thợ bánh. Việc nào mà người trong khung *có* biết thì cô cũng xếp một người lính, tức là ở đĩa và ở thìa. Tất cả là $3+2=5$.

Dải nào cũng có lính trông chưa? Một dải ruy băng hoặc bắt đầu từ ngoài khung, hoặc bắt đầu từ trong khung. Bắt đầu từ ngoài thì có lính ở ngay đầu ấy. Bắt đầu từ trong thì nó dẫn tới một việc mà người trong khung biết, và ở đầu kia có lính. Không còn loại dải nào khác.

![Hình 3. Năm cặp thật và năm lính gác. Ba người lính ở những người ngoài khung, hai người lính ở những việc mà trong khung có biết.](figs/03-vi.svg)

| Đếm cái gì | Đếm thế nào | Số |
| --- | --- | --- |
| số cặp khi có việc giấy | ai cũng có việc | 7 |
| số cặp thật | trong bảy cặp có nhiều nhất hai việc giấy | 5 |
| lính gác ở người | mọi người ngoài nhóm thiếu nhiều nhất | 3 |
| lính gác ở việc | những việc mà nhóm ấy biết | 2 |

Đếm cách nào cũng ra $5$. Khi đếm lính, ta bắt đầu từ bảy người, bớt bốn người trong khung rồi thêm hai việc của họ, vậy là $7-4+2=5$. Khi đếm cặp, ta bỏ đi hai việc giấy, vậy là $7-2=5$. Cả hai lần, số bảy đều bớt đi hai, và hai chính là số việc mà nhóm thiếu nhiều nhất còn thiếu.

![Hình 4. Không có dải nào đi từ nhóm thiếu nhiều nhất tới một việc mà nhóm không biết. Vì thế xếp lính ở hai chỗ là đủ.](figs/04-vi.svg)

Giáo sư Abel hỏi với một danh sách khác thì sẽ ra sao. Mọi người làm lại mọi bước của buổi sáng, chỉ thay các con số. Nếu không có nhóm nào thiếu thì ai cũng có việc, và cứ xếp cho mỗi người một lính gác. Còn không thì nhóm thiếu nhiều nhất thiếu một số việc nào đó. Ta bịa ra đúng bấy nhiêu việc giấy, ai cũng có việc, rồi ta gỡ giấy xuống. Nhóm ấy cũng chỉ chỗ cho lính gác, và số lính đúng bằng số cặp còn lại.

Hôm thứ Hai quy tắc là số cặp không vượt quá số lính gác. Nhưng chưa ai biết có phải lúc nào cũng làm cho hai số bằng nhau được không. Bây giờ thì biết rồi. *Nếu có hai bên thì số cặp nhiều nhất và số lính gác ít nhất bao giờ cũng bằng nhau.* Vậy cách ghép nào đã tốt nhất thì cũng chứng minh được, chỉ cần vài người lính gác.

## Vẫn chuyện ấy, trong một bảng số

Bác thư ký tin bảng số hơn tin ruy băng. Bác kẻ một bảng, mỗi người một hàng, mỗi việc một cột, rồi viết $1$ nếu người ấy biết việc ấy, viết $0$ nếu không.

Trong bảng này một cặp là gì? Là một số $1$. Trong một cách chia không có hai cặp nào chung người hay chung việc, vậy trong các số 1 được chọn không có hai số nào cùng hàng hay cùng cột. Còn lính gác là gì? Là người trông mọi số 1 của một hàng, hoặc mọi số 1 của một cột. Bác thư ký không bao giờ gạch xóa, nên thay cho mỗi người lính bác đặt một cây thước lên một hàng hoặc một cột.

![Hình 5. Bảng của bác thư ký. Năm cây thước che hết mọi số 1. Năm số 1 được khoanh tròn đều khác hàng, khác cột.](figs/05-vi.svg)

Bây giờ định lý chẳng còn dính gì đến người hay việc nữa. Trong một bảng bất kỳ gồm các số 0 và 1, ta có thể tìm thật nhiều số 1 sao cho không có hai số nào cùng hàng hay cùng cột. Ta cũng có thể tìm thật ít cây thước sao cho chúng che hết mọi số 1. Hai con số ấy bằng nhau.

## Ba bà cô

Oliver muốn biết chỗ nào trong chứng minh cần đến hai bên. Đến chiều thì cậu có câu trả lời. Ba bà cô của bác thư ký đến dự tiệc, sớm mất ba ngày. Trong sảnh chỉ có một chiếc trường kỷ cho hai người, và bà nào cũng muốn ngồi đó với từng bà kia.

Ba bà cô thì chỉ được một cặp, bà thứ ba đứng cạnh trường kỷ. Nhưng nếu lính gác phải trông cả ba mối thân tình thì một người lính không đủ. Mối thân tình giữa hai bà kia sẽ không có ai trông. Vậy phải cần hai người lính.

![Hình 6. Ba bà cô. Nhiều nhất có một cặp, nhưng phải cần hai lính gác.](figs/06-vi.svg)

Chứng minh hỏng ở chỗ nào? Alice thử bịa ra một thứ gì đó cho bà cô bị thừa. Nhưng muốn bịa ra một việc thì phải có một bên để ghim nó lên, mà ở đây không có bên nào khác. Chỉ có các bà cô. Chứng minh cần có bên việc, vì các tấm thẻ giấy được ghim ở đó. Không có hai bên thì điều ấy có thể sai, như với năm em nhỏ ngoài bậc thềm.

## Con đường đã đi

![Hình 7. Từ mấy chiếc tạp dề đến một định lý về bảng số.](figs/07-vi.svg)

Bác thư ký gửi đơn đặt hàng đi. *Năm tạp dề. Lý do: ba người và hai việc trông được mọi dải ruy băng.* Rồi bác khoác áo, nhưng chưa ra tới cửa thì đã phải quay lại. Thêm nhiều khách nữa vừa đến, mang theo túi và hộp. Quán trọ đã hết chỗ, nên họ phải ngủ ngay trong sảnh, trên giường xếp. Vị nào cũng có điều muốn nói về chuyện ấy. Người thì chỉ ngủ được sát tường, người thì phải gần lò sưởi, người thì nhất định không nằm cạnh cây kèn trombone.

Có bao nhiêu người được giường vừa ý, bây giờ câu hỏi ấy đã có lời đáp. Nhưng muốn xem mọi nhóm của hai mươi người khách thì phải mất chừng một triệu bước, mà xem xong cũng chỉ được con số. Vậy làm sao tìm ra chính cách chia, giữa đêm khuya, khi mọi người đã mặc áo ngủ cả rồi?

## Bí mật toán học

Cho một đồ thị có hai phía $X$ và $Y$. Với mỗi nhóm $S$ trong $X$, gọi $N(S)$ là tập hợp các đỉnh kề của nhóm ấy, như ở truyện trước.

> **Định lý Kőnig:** trong đồ thị hai phía, số cạnh lớn nhất của một ghép cặp bằng số đỉnh nhỏ nhất của một phủ đỉnh.
>
> **Số thiếu:** gọi $d$ là giá trị lớn nhất của $\lvert S\rvert-\lvert N(S)\rvert$ khi $S$ chạy qua mọi nhóm trong $X$. Nhóm rỗng cũng được tính, nên $d\ge0$. Ghép cặp lớn nhất có đúng $\lvert X\rvert-d$ cạnh.
>
> **Vì sao được nhiều cặp đến thế:** thêm $d$ đỉnh mới vào $Y$ và nối chúng với mọi đỉnh của $X$. Theo định lý Hall thì đỉnh nào của $X$ cũng có đôi. Trong đó nhiều nhất $d$ đỉnh ghép với đỉnh mới.
>
> **Vì sao ít lính gác đến thế mà đủ:** cho $S$ là nhóm có số thiếu lớn nhất. Các đỉnh của $X$ nằm ngoài $S$, cùng với $N(S)$, chạm tới mọi cạnh, và số đỉnh ấy là
>
> $$\lvert X\rvert-\lvert S\rvert+\lvert N(S)\rvert=\lvert X\rvert-d.$$

Với một bảng gồm các số 0 và 1, hãy chọn các số 1 sao cho không có hai số nào cùng hàng hay cùng cột. Chọn được nhiều nhất bao nhiêu số thì cũng cần ít nhất bấy nhiêu hàng và cột để che hết mọi số 1.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
| --- | --- | --- |
| Số thiếu | Bốn người, hai việc, thiếu hai | Biết sẽ thừa ra mấy người |
| Việc bịa ra | Khen súp ngon | Đổi "không phải ai cũng có việc" thành "ai cũng có việc", rồi trừ đi |
| Định lý Kőnig | Năm cặp và năm lính gác | Chứng minh một cách ghép là tốt nhất |
| Chỗ cho lính gác | Ở người ngoài khung và ở việc của khung | Tìm ra lý do mà không nhờ may |
| Số 1 và cây thước | Bảng số dưới năm cây thước | Vẫn định lý ấy, nhưng cho bảng số |
| Không có hai bên | Ba bà cô và một chiếc trường kỷ | Nhớ chỗ mà chứng minh cần đến hai bên |

## Thử nghĩ xem

1. Một bảng có ba hàng, năm cột, ô nào cũng là số $1$. Chọn được nhiều nhất mấy số 1 mà không có hai số nào cùng hàng hay cùng cột? Cần mấy cây thước?
2. Sáu ngôi nhà nằm dọc một con phố, nhà nào cũng có hàng rào nối với nhà kế tiếp. Chọn được nhiều nhất mấy cặp nhà cạnh nhau, nếu không nhà nào ở trong hai cặp? Cần mấy lính gác đứng ở các nhà để hàng rào nào cũng có người trông? Với bảy ngôi nhà thì sao?
3. Trong một danh sách mười người, nhóm thiếu nhiều nhất thiếu ba việc. Bao nhiêu người có việc? Chứng minh cần mấy việc giấy, và nếu bớt đi một việc giấy thì hỏng ở đâu?

::: {.answers}
**Lời giải.** 1. Ba số 1, chẳng hạn nằm trên một đường chéo, và ba cây thước, mỗi hàng một cây. 2. Sáu nhà: ba cặp, là 1 với 2, 3 với 4, 5 với 6, và ba lính gác ở các nhà 2, 4 và 6. (Họ trông được cả hàng rào giữa 2 và 3, giữa 4 và 5.) Bảy nhà: vẫn ba cặp, và ba người lính ấy trông luôn được hàng rào giữa 6 và 7. Con phố có hai bên theo nghĩa của ta: bên số nhà chẵn và bên số nhà lẻ. 3. Bảy người. Cần ba việc giấy. Nếu chỉ có hai thì nhóm thiếu nhiều nhất vẫn thiếu một việc, nên không có cách chia cho tất cả mọi người.
:::

## Ghi chú lịch sử

**Phương pháp Hungary.** Năm 1931 Kőnig công bố định lý về số cặp và số lính gác. Cũng năm ấy, Jenő Egerváry ở Budapest đưa định lý đi xa hơn, tới những bảng mà mỗi ô có một cái giá. Đó là câu hỏi của một bác thư ký muốn ai cũng có việc mà lại phải trả ít tiền nhất. Về sau Harold Kuhn dùng ý tưởng của Egerváry để làm ra một phương pháp nhanh giải được câu hỏi ấy, và ông đặt tên cho nó là phương pháp Hungary. Ngày nay người ta vẫn học nó dưới tên này. Kőnig không còn sống để thấy điều đó. Ông xuất thân từ một gia đình Do Thái, và từng giúp những nhà toán học bị truy bức. Tháng 10 năm 1944, một chính phủ mới ở Budapest quay sang bức hại người Do Thái trong thành phố, và chính ông cũng gặp nguy hiểm. Ông tự kết liễu đời mình ngày 19 tháng 10 năm 1944.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Jenő Egerváry" và "Dénes Kőnig", MacTutor History of Mathematics.*
