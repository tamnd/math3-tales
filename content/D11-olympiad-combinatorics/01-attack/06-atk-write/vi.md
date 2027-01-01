---
title: Bài đúng mà không được điểm
form: 2
quote: "Hai bên ấy chưa bao giờ đồng ý với nhau, mà tôi thì đứng giữa."
by: "Cái trụ của chiếc cân đĩa"
---

Oliver tìm ra bài của mình ngay, vì đó là tờ không có dấu đúng. Cậu đã nộp từ sáng, ở gian có chiếc cân đĩa to, và cả ngày cứ nghĩ tới là thấy vui. Giờ tờ giấy ấy treo trên bảng, cạnh một tờ khác giải cùng câu đố, ký tên bằng mỗi chữ K, có dấu đúng dài bằng bàn tay. Ông Talbrisk bài nào cũng tự đọc lấy. Ông đang đứng trước hai tờ giấy, mỗi vành tai gài một viên phấn. Câu đố in ở phía trên.

*Có các quả cân 1, 2, 3, và cứ thế đến n ki-lô-gam, mỗi loại một quả. Hãy đặt tất cả lên hai đĩa cân sao cho hai đĩa nặng bằng nhau. Với những số n nào thì làm được?*

![Hình 1. Chiếc cân, và các quả cân khi n = 5. Cả năm quả đều phải lên đĩa.](figs/01-vi.svg)

Bạn hãy cắt mấy mẩu giấy, ghi các số $1$, $2$, $3$ rồi thử. Sau đó thêm số $4$, rồi thêm số $5$. Bạn sẽ ghi những số nào vào bài của mình? Và còn ghi thêm gì nữa?

## Bài của Oliver viết gì

Đó không phải một bài làm ẩu. Cậu đã bỏ ra hai tiếng đồng hồ.

*Làm được với 3, 4, 7, 8, 11, 12, 15, 16, và cứ thế. 1+2=3, rồi 1+4=2+3, rồi 1+2+4+7=3+5+6, rồi 1+4+5+8=2+3+6+7. Tôi đã làm cả 11, 12, 15 và 16. Với 5, 6, 9 và 10, tôi thử rất lâu mà không được.*

"Nhưng có chỗ nào sai đâu!" Oliver nói. Ông Talbrisk công nhận chẳng có chỗ nào sai, và K cũng ghi đúng các số ấy. Còn thiếu gì thì ông không nói. Ông bỏ mũ xuống và nhìn quanh xem trao cho ai được.

Giáo sư Abel đội mũ vào. Ông tuyên bố từ giờ phút này ông là người đọc đa nghi nhất trần đời. Ông chưa gặp Oliver bao giờ, ông không biết hai tiếng đồng hồ dài chừng nào, trong tay ông chỉ có tờ giấy. Ông đọc dòng đầu rồi chỉ ngón tay vào chữ "và cứ thế". Với $100$ có làm được không?

Oliver chưa thử $100$. Nhưng từ đầu tới giờ cứ hai số được lại hai số không kia mà! Alice nhắc rằng trên chiếc vòng, có một quy luật cũng đúng năm lần liền, tới chốt thứ sáu thì hết đúng. Tám ví dụ vẫn chỉ là tám ví dụ.

Rồi ngón tay chuyển xuống dòng cuối. Với năm quả cân, Oliver đã thử rất lâu. Cậu thử mấy cách? Chín. Thế có tất cả mấy cách?

Mỗi quả cân lên một trong hai đĩa, vậy có $2\cdot2\cdot2\cdot2\cdot2=32$ cách. Đổi hai đĩa cho nhau thì không ra gì mới, nên còn lại $16$. Vậy với năm quả cân, ta *có thể* thử cho bằng hết.

![Hình 2. Tất cả mười sáu cách đặt năm quả cân lên hai đĩa. Dưới mỗi cách là số ki-lô-gam trên từng đĩa.](figs/02-vi.svg)

Không chỗ nào hai số bằng nhau. Vậy với $n=5$ thì xong, và Oliver đúng. Nhưng tấm thẻ hỏi về mọi số, mà số tiếp theo là $6$, với $32$ cách. Với năm mươi quả cân thì có

$$2^{49}=562\,949\,953\,421\,312$$

cách, và cứ mỗi giây thử một cách thì mất hơn mười bảy triệu năm. Đi lối này không bao giờ hết, vì lúc nào cũng còn số tiếp theo. Một trăm lần thử không được chẳng nói gì về lần thứ một trăm linh một.

Oliver gỡ tờ giấy xuống, lật ra mặt sau. Mặt sau còn trắng.

## Cho mọi số trong danh sách

Trước hết là chữ "và cứ thế". Alice đặt bốn mẩu giấy của $n=4$ xuống sàn, $1$ và $4$ một bên, $2$ và $3$ một bên. Rồi cô đặt bốn số tiếp theo xuống dưới: $5$ và $8$ một bên, $6$ và $7$ một bên. Bên nào cũng được $13$.

Đây không phải chuyện may. Trong bốn số liền nhau bất kỳ, hai số ngoài nặng bằng hai số trong:

$$a+(a+3)=(a+1)+(a+2) .$$

Vậy thêm bốn quả nữa thì chiếc cân đang thăng bằng vẫn thăng bằng. Từ $4$ ta tới $8$, tới $12$, và sau hai mươi lăm khối như thế là tới $100$. Còn từ $3$, nhờ $1+2=3$, ta tới $7$, tới $11$ và tới $99$.

![Hình 3. Mười một và mười hai quả cân chia thành từng khối bốn quả. Ô cam lên một đĩa, ô trắng lên đĩa kia.](figs/03-vi.svg)

Giờ không cần tới các ví dụ nữa. Thay cho chúng là một quy tắc, chỉ rõ với mỗi số trong danh sách thì quả cân nào đặt lên đĩa nào.

## Cho mọi số còn lại

Còn những số kia? Thử bao nhiêu cũng không giúp được. Phải có một lý do chặn hết mọi cách cùng một lúc, kể cả những cách chưa ai nghĩ tới.

Giả sử có người tới bảo rằng làm được. Vậy thì hai đĩa nặng như nhau, và tất cả các quả cân cộng lại nặng gấp đôi một đĩa. Thế nên tổng phải là số *chẵn*. Năm quả cân có tổng $1+2+3+4+5=15$, mà $15$ là số lẻ. Chỉ một câu ấy là xong cả mười sáu cách.

| Cân từ 1 đến | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tổng | 1 | 3 | 6 | 10 | 15 | 21 | 28 | 36 | 45 | 55 |
| Chẵn hay lẻ | lẻ | lẻ | chẵn | chẵn | lẻ | lẻ | chẵn | chẵn | lẻ | lẻ |

Lại một quy luật, và người đội mũ lại hỏi có đúng mãi không. Lần này Oliver đã chờ sẵn. Bốn quả cân liền nhau nặng

$$a+(a+1)+(a+2)+(a+3)=4a+6 ,$$

và với số $a$ nào thì đó cũng là số chẵn. Thêm một số chẵn thì tổng đang chẵn vẫn chẵn, đang lẻ vẫn lẻ. Với $1$ và $2$ quả cân, tổng là số lẻ, nên với $5$ và $6$, với $9$ và $10$, rồi cứ cách bốn số một, tổng đều lẻ. Những chỗ ấy không làm được.

![Hình 4. Tổng được xếp thành từng cặp ki-lô-gam. Với 5 và 6 quả cân, có một ki-lô-gam lẻ đôi; với 7 và 8 thì ki-lô-gam nào cũng có đôi.](figs/04-vi.svg)

Giờ mỗi số đều nằm ở một trong hai danh sách. Giữa hai danh sách không sót số nào, và bài giải đã đủ.

## Bài viết lại

| Người đọc hỏi | Bài cũ | Bài mới |
|---|---|---|
| Những số nào? | 3, 4, 7, 8 "và cứ thế" | Mọi số chia cho $4$ dư $3$ hoặc dư $0$ |
| Với mỗi số ấy thì làm sao? | Tám ví dụ | Bắt đầu bằng $1+2=3$ hoặc $1+4=2+3$. Sau đó trong mỗi khối bốn quả, hai quả ngoài lên đĩa trái, hai quả trong lên đĩa phải |
| Vì sao không còn số nào khác? | "Tôi thử rất lâu" | Hai đĩa bằng nhau thì tổng chẵn. Với các số còn lại, tổng lẻ |

Bài mới chẳng dài hơn bài cũ là mấy. Ông Talbrisk đọc xong, rút viên phấn sau tai trái, đánh một dấu đúng tràn cả ra ngoài mép giấy. Riêng giáo sư Abel thì vẫn chưa hết đa nghi. Ông muốn biết ai đã đếm số đĩa cân, và phấn trắng có trắng thật không, cho tới khi Alice nhấc chiếc mũ khỏi đầu ông.

::: {.verse}
**Người đọc đội mũ**

| Người đâu đội mũ rộng vành,
| Cầm tờ giấy ngắn đọc quanh mấy lần.
| Bạn ghi "cứ thế" thay phần,
| Ông liền hỏi: chín mốt cân thế nào?
| Bạn rằng: tớ thử biết bao,
| Ông cười: một cách lọt rào thì sao?
| Khi không còn chỗ hỏi vào,
| Ông đưa tay ngả mũ chào, xong xuôi.
:::

Ta nhận ra loại câu đố này ở câu hỏi. Trong đó có chữ "với những số nào" hoặc "tìm tất cả". Khi ấy lời giải có ba phần: **danh sách**, **cách làm** cho từng thứ trong danh sách, và **lý do** vì sao không còn thứ nào khác. Câu hỏi "nhiều nhất là bao nhiêu" cũng có đúng ba phần ấy: con số, một ví dụ đạt được con số đó, và lý do vì sao không ai làm được hơn. Còn nếu đề bài ghi "chứng minh rằng" thì phần đầu đã in sẵn, việc của ta là viết ra các lý do.

## Một bài trông rất đẹp

Dưới hai tờ giấy còn treo tờ thứ ba, chữ nắn nót. Danh sách ở đó cũng đúng, kèm một lý do duy nhất: "Hễ tổng chẵn thì làm được."

Nghe giống bài mới của Oliver, nhưng câu này đã bị lộn ngược. Ta thấy rằng tổng *phải* chẵn. Nhưng chẵn thì đã xong chưa? Hãy lấy ba quả cân khác: $1$, $1$ và $4$. Tổng của chúng là $6$, mỗi đĩa phải mang $3$. Mà quả $4$ thì vẫn phải lên một đĩa nào đó.

![Hình 5. Các quả cân 1, 1 và 4 có tổng chẵn, vậy mà không cách nào làm hai đĩa bằng nhau. Cách này là gần nhất.](figs/05-vi.svg)

Tổng chẵn là điều kiện **cần**: thiếu nó thì không làm được. Nhưng đó không phải điều kiện **đủ**: có nó vẫn chưa chắc làm được. Với các quả cân từ $1$ đến $n$ thì điều kiện ấy lại đủ, và ta biết vậy chỉ nhờ những khối bốn quả đã cho ta cách làm. Viết đẹp khiến một lý do dễ đọc hơn, chứ không biến lý do sai thành đúng.

## Con đường đã đi

![Hình 6. Ba phần của lời giải, và một người hỏi cho ra đủ.](figs/06-vi.svg)

Trời đã muộn, đèn dọc phố đang được thắp lên. Ra tới cửa, ông Talbrisk trả lại tiền vé, dù vé không mất tiền, và đưa thêm một nắm hạt đậu. Ông bảo những trò này chẳng cần tới phố của ông cũng chơi được. Tối nay, với mười đồng xu, một cái đĩa, một cây bút chì và nắm đậu này, bạn thử được những gì?

## Bí mật toán học

> **Định lý:** các quả cân $1,2,\dots,n$ chia được thành hai nhóm nặng bằng nhau khi và chỉ khi $n$ chia cho $4$ dư $0$ hoặc dư $3$.
>
> **Làm được:** bắt đầu bằng $1+4=2+3$ hoặc $1+2=3$. Sau đó chia từng khối bốn quả tiếp theo nhờ
> $$a+(a+3)=(a+1)+(a+2) .$$
>
> **Những số còn lại không được:** nếu mỗi nhóm nặng $s$ thì tổng bằng $2s$, là số chẵn. Với $n=1$ và $n=2$, tổng là số lẻ, mà thêm bốn quả cân là thêm $4a+6$, một số chẵn. Vậy tổng vẫn lẻ với $n=5,6,9,10,\dots$
>
> **Một lời giải đủ** cho câu hỏi "tìm tất cả" có ba phần: danh sách, cách làm cho từng thứ trong danh sách, và lý do loại mọi thứ còn lại.

Cụm từ "khi và chỉ khi" gộp hai câu: với những số $n$ ấy thì làm được, và với mọi số $n$ khác thì không. Chữ $a$ là quả cân nhẹ nhất trong một khối. Dấu ba chấm sau số $10$ nghĩa là cứ cộng thêm $4$ vào hai số cuối mà đi tiếp.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Người đọc đa nghi | Giáo sư Abel đội mũ, chỉ ngón tay vào chữ "và cứ thế" | Tìm chỗ hổng trong bài của chính mình |
| Cách làm cho từng số | Hai quả ngoài cân với hai quả trong | Đặt một quy tắc vào chỗ các ví dụ |
| Lý do loại mọi số còn lại | Hai đĩa bằng nhau thì tổng chẵn | Giải quyết mọi cách cùng một lúc |
| Khi và chỉ khi | Hai danh sách kề nhau, không hở chỗ nào | Nói rằng đủ cả hai nửa |
| Cần mà chưa đủ | Quả cân 4 phải lên một đĩa nào đó | Không lộn ngược một câu khi chưa kiểm tra |

## Thử nghĩ xem

1. Hãy viết ra một cách chia với $n=15$. Mỗi đĩa mang bao nhiêu?
2. Giờ có ba đĩa, và cả ba phải nặng bằng nhau. Hãy chỉ ra rằng làm được với các quả cân từ $1$ đến $5$. Vì sao từ $1$ đến $4$ thì không được? Và vì sao từ $1$ đến $3$ cũng không được, dù tổng $6$ chia hết cho $3$?
3. Có người nộp bài về trò đếm tới năm mươi: "Phải mở đầu bằng số 1." Bài ấy có phần nào trong ba phần, và còn thiếu gì?

::: {.answers}
**Lời giải.** 1. Chẳng hạn một đĩa có $1,2$ rồi $4,7$ rồi $8,11$ rồi $12,15$, đĩa kia có $3$ rồi $5,6$ rồi $9,10$ rồi $13,14$. Mỗi đĩa mang $60$, một nửa của $120$. 2. Tổng là $15$, nên mỗi đĩa được $5$: $5$, $1+4$ và $2+3$. Các quả từ $1$ đến $4$ có tổng $10$, không chia hết cho $3$. Với các quả từ $1$ đến $3$, mỗi đĩa phải mang $2$, mà riêng quả $3$ đã nặng hơn. Vậy chia hết cho $3$ là điều kiện cần, nhưng chưa đủ. 3. Chỉ có danh sách, gồm một số $1$. Còn thiếu cách thắng sau khi nói $1$, tức là đáp $a$ bằng $7-a$, và lý do vì sao các số từ $2$ đến $6$ không thắng: sau những số ấy người kia nói được $8$.
:::

## Ghi chú lịch sử

**Quả cân trong một kỳ thi.** Ở kỳ Olympic Toán học Quốc tế năm 2011, bài số 4 cũng nói về một chiếc cân. Có $n$ quả cân nặng $1,2,4,8$, cứ thế, quả sau gấp đôi quả trước. Người ta đặt lần lượt từng quả lên hai đĩa, và không lúc nào đĩa phải được nặng hơn đĩa trái. Có bao nhiêu cách làm như thế? Câu hỏi này cũng đòi một con số, kèm lý do vì sao đúng là con số ấy. Như mọi bài ở đó, bài này được tối đa bảy điểm.

*Nguồn: [IMO 2011, đề thi](https://www.imo-official.org/assets/documents/problems/2011/2011_eng.pdf) và [Quy chế của IMO](https://www.imo-official.org/documents/RegulationsIMO.pdf).*

**Điểm được cho thế nào.** Ở kỳ thi ấy, không ai được điểm vì một cảm giác. Mỗi bài có một bản hướng dẫn chấm, ghi trước phần nào của lời giải đáng mấy điểm, và hội đồng thi phải thông qua bản ấy. Điểm của một bài là số nguyên, cao nhất là bảy. Vậy một bài như bài đầu của Oliver sẽ không bị bỏ đi. Bài ấy được số điểm xứng với những phần đã có, nhưng không được bảy.

*Nguồn: [Quy chế của IMO](https://www.imo-official.org/documents/RegulationsIMO.pdf); hai câu cuối là ý kiến của chúng tôi.*
