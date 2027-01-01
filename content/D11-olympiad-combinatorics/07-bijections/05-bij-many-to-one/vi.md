---
title: Đứng sát bên nhau
form: 2
quote: "Chúng tôi đứng cạnh nhau đã bốn mươi năm. Phải có một người cầm ô chứ."
by: "Một ông đội mũ, khi được hỏi bí quyết của cuộc hôn nhân bền lâu"
---

Cặp đôi đội mũ muốn soi gương xem mình đứng bên nhau đẹp đến mức nào. Cặp đôi đeo găng thì muốn biết mình trông ra sao khi có người khác đứng giữa. Thế là cả bốn người hẹn nhau thử cho hết mọi thứ tự đứng thành hàng, và lần nào cũng phải ngắm cho thật kỹ.

Cô lau gương được nhờ ghi điểm trên một tấm bảng con. Ở bên trái, cô gạch một gạch cho mỗi hàng không có cặp nào đứng sát bên nhau. Ở bên phải, cô gạch cho mỗi hàng có **ít nhất một cặp đôi đứng sát bên nhau**. Trước khi bắt đầu, cô muốn kẻ đường ngăn giữa hai bên, và phải có một bên được nhiều chỗ hơn.

**Bên nào sẽ có nhiều gạch hơn? Nếu có ba cặp đôi, hay mười cặp đôi, thì có vẫn là bên ấy không?**

Cô không hỏi hai con số. Cô chỉ muốn biết nên kẻ đường ngăn ở đâu.

![Hình 1. M và m là cặp đôi đội mũ, G và g là cặp đôi đeo găng. Hàng ở bên trái của bảng không có cặp nào đứng sát nhau. Hàng ở bên phải có một cặp.](figs/01-vi.svg)

Đứng sát bên nhau nghĩa là không có ai đứng giữa. Trong hai người, ai đứng bên trái cũng được. Mỗi hàng bắt đầu từ bên trái, nên người đứng đầu là người ngoài cùng bên trái. Bạn hãy viết M, m, G, g lên bốn mảnh giấy rồi xếp thử vài hàng. Bạn sẽ trả lời cô thế nào?

## Một nửa số hàng, rồi một phần ba

Oliver chỉ xét riêng cặp đôi đội mũ. Họ có thể đứng ở vị trí 1 và 2, hoặc 2 và 3, hoặc 3 và 4. Họ có thể đứng M m hoặc m M, còn hai người kia cũng có hai thứ tự. Như vậy là $3\cdot2\cdot2=12$ hàng. Tất cả có $4\cdot3\cdot2\cdot1=24$ hàng. Vậy trong một nửa số hàng, chỉ riêng cặp đội mũ đã đủ, còn cặp đeo găng chỉ có thể góp thêm. Chẳng hạn hàng M G g m cũng thuộc về bên phải. Thế thì hàng có cặp đứng sát nhau nhiều hơn hàng không có.

Cậu nói hoàn toàn đúng, và đường ngăn có thể kẻ được rồi. Nhưng đúng lúc ấy một cặp đôi thứ ba quàng khăn dài bước vào và cũng xin tham gia.

![Hình 2. Trong tất cả các hàng, có bao nhiêu hàng mà cặp đội mũ đứng sát nhau. Với bốn người là một nửa, với sáu người chỉ còn một phần ba.](figs/02-vi.svg)

Sáu người có $6\cdot5\cdot4\cdot3\cdot2\cdot1=720$ thứ tự. Bây giờ cặp đội mũ có năm chỗ để đứng sát nhau, hai thứ tự, và bốn người kia có 24 thứ tự: $5\cdot2\cdot24=240$. Chỉ còn một phần ba. Cặp đeo găng cũng được một phần ba, cặp quàng khăn cũng thế. Ba phần ba thì là tất cả, nhưng hàng nào có hai cặp đứng sát nhau đã bị đếm hai lần, hàng có ba cặp thì bị đếm đến ba lần. Vậy bên phải được hơn một phần ba và chưa đến tất cả. Còn mốc một nửa thì sao? Cách đếm của Oliver không trả lời được, và khi có mười cặp đôi thì riêng một cặp chỉ được một phần mười.

## Người đứng đầu bước sang

Cô bé Alice không nhìn những cặp đang đứng bên nhau. Cô nhìn một hàng mà chẳng ai được đứng cạnh bạn mình: M G m g. Đứng đầu là ông đội mũ, còn vợ ông chỉ cách đó hai bước. Alice thấy thương ông, bèn cho ông bước sang.

![Hình 3. Chuyến đi. Người đứng đầu rời chỗ và đến đứng ngay trước bạn mình. Phần dưới là lối về.](figs/03-vi.svg)

Từ đó cô đặt ra một quy tắc cho mọi hàng không có cặp nào đứng sát nhau: **người đứng đầu đi dọc theo hàng và đến đứng ngay trước bạn mình.** Những người khác giữ nguyên thứ tự. Ta gọi quy tắc ấy là *chuyến đi*. Sau đó trong hàng có gì mới? Ta chỉ cần xem những chỗ mà chuyến đi đã làm thay đổi.

| Hai người cạnh nhau | Có phải một cặp đôi không? |
|---|---|
| người đi và người vốn đứng thứ hai | Họ không còn cạnh nhau nữa |
| người đi và bạn mình | Phải |
| người đi và người bây giờ đứng ngay trước người đi | Không, vì mỗi người chỉ có một bạn |
| mọi chỗ cạnh nhau khác | Không, vì họ vốn đã cạnh nhau, mà lúc trước không có cặp nào đứng sát nhau |

Vậy sau chuyến đi có đúng một cặp đôi đứng sát nhau. Mỗi hàng thuộc bên trái của bảng đã thành một hàng thuộc bên phải.

::: {.verse}
**Bước sang**

| Người đầu đưa mắt nhìn sang,
| Bạn mình đứng ở giữa hàng, cách xa.
| Bước chân đến cạnh người ta,
| Cả hàng có đúng một nhà sánh đôi.
| Lối về cũng chẳng xa xôi,
| Người bên trái lại về nơi khởi hành.
:::

## Không ai phải ngồi chung ghế

Cô lau gương đã quen chuyện này từ những sáng chủ nhật, khi bọn trẻ kéo đến. Cô không bao giờ đếm chúng. Cô để mỗi em ngồi một ghế riêng, và nếu cuối cùng còn ghế trống thì số ghế nhiều hơn số trẻ.

Nhưng mỗi em phải có ghế của mình. Vậy có khi nào hai hàng khác nhau lại thành cùng một hàng sau chuyến đi không? Không, vì chuyến đi nào cũng quay về được. Trong hàng mới có đúng một cặp đứng sát nhau. Người bên trái của cặp ấy chính là người đã đi, và chỗ xuất phát bao giờ cũng là chỗ đầu tiên. Nhờ thế, nhìn hàng mới là biết hàng cũ.

![Hình 4. Cả tám hàng không có cặp nào đứng sát nhau, và tám hàng mà chúng biến thành. Phía dưới là những hàng mà không hàng nào biến thành.](figs/04-vi.svg)

Điều này cho biết: số hàng có cặp đứng sát nhau ít nhất cũng bằng số hàng không có. Nhưng cô lau gương muốn biết bên nào **nhiều hơn**. Muốn vậy thì phải có một chiếc ghế trống. Tìm nó không khó: M m G g. Ở đây có hai cặp đứng sát nhau, mà sau chuyến đi bao giờ cũng chỉ có một. Vì vậy không hàng nào biến thành hàng này.

Bây giờ hãy xem ta đã dùng những gì. Trong hàng cũ, bạn của người đứng đầu không đứng ở vị trí thứ hai, mỗi người chỉ có một bạn, và có một hàng nào đó mà hai cặp cùng đứng sát nhau. Với ba cặp hay mười cặp, tất cả đều đúng. Trong hàng M K G m k g, với K và k là cặp quàng khăn, M bước sang chỗ m và ta được K G M m k g.

![Hình 5. Ba cặp đôi. Ở trên, người đứng đầu bước sang như trước. Ở dưới là hai hàng mà không hàng nào biến thành.](figs/05-vi.svg)

Vậy khi có từ hai cặp trở lên, bên phải luôn được nhiều gạch hơn. Với một cặp đôi thì chỉ có hai hàng M m và m M, và cả hai đều thuộc về bên phải. Cô lau gương kẻ đường ngăn, dành cho bên phải nhiều chỗ hơn.

| Số cặp | Tất cả các hàng | Không có cặp nào sát nhau | Đúng một cặp | Từ hai cặp |
|---:|---:|---:|---:|---:|
| 1 | 2 | 0 | 2 | 0 |
| 2 | 24 | 8 | 8 | 8 |
| 3 | 720 | 240 | 288 | 192 |

Những số này có được nhờ xem hết tất cả các hàng. Chúng hợp với chuyến đi: số ở cột "Không có cặp nào sát nhau" không bao giờ lớn hơn số ở cột "Đúng một cặp". Với ba cặp đôi là 240 và 288, còn thiếu 48. Đó là những hàng mà cặp duy nhất đứng ngay ở hai chỗ đầu tiên. Không hàng nào biến thành những hàng ấy: lúc trước người bạn đứng ở vị trí thứ ba trở đi, nên sau chuyến đi luôn có người đứng trước cặp đôi.

## Điều chuyến đi không cho biết

Có người hỏi bên phải sẽ có bao nhiêu gạch. Với hai cặp đôi là 16, với ba cặp đôi là 480, nhưng chuyến đi không nói ra điều ấy. Chuyến đi chỉ so sánh, không đếm. Vậy bạn hãy nghĩ đến một chuyến đi một chiều khi câu hỏi là "bên nào nhiều hơn?" hay "có ít nhất bằng nhau không?", và khi không ai cần đến hai con số.

Cũng không phải chuyến đi nào cũng giúp được. Cứ cho cặp đội mũ lên đứng đầu, luôn M trước rồi đến m, dù lúc trước hàng thế nào. Khi ấy cả 24 hàng chỉ biến thành hai hàng, M m G g và M m g G. Chẳng ai vì thế mà bảo 24 không lớn hơn 2. Ở đây bọn trẻ ngồi chồng lên nhau, mỗi ghế mười hai em.

## Con đường đã đi

![Hình 6. Bốn kiểu đi từ danh sách bên trái sang danh sách bên phải, và điều mỗi kiểu cho biết.](figs/06-vi.svg)

| Chuyến đi | Ta biết được gì | Đã gặp ở đâu |
|---|---|---|
| Khác nhau thì vẫn khác nhau, và bên phải không sót thứ nào | hai bên bằng nhau | Tấm ván ở truyện 7.1, những viên bi ở truyện 7.4 |
| Khác nhau thì vẫn khác nhau, nhưng bên phải còn sót | bên trái ít hơn | Các cặp đôi |
| Lần nào cũng có cùng một số thứ gặp nhau, và bên phải không sót thứ nào | được phép chia | Bánh xe ở truyện 7.2 |
| Có gặp nhau, chỗ nhiều chỗ ít | bên phải không nhiều hơn bên trái, nếu không sót thứ nào | Cái máy gom hai đống ở truyện 7.4 |

::: {.verse}
**Ghế và trẻ con**

| Mỗi em ngồi một ghế,
| Còn một ghế chưa ngồi.
| Thế là ghế nhiều hơn,
| Chẳng cần đếm từng người.
|
| Còn hỏi bao nhiêu ghế,
| Hay mấy em đến chơi,
| Thì cách này chịu thua,
| Phải đếm mới trả lời.
:::

Các cặp đôi bắt đầu với hàng đầu tiên, và xem chừng trước nửa đêm họ chưa xong được. Trên chiếc ghế dài cạnh cửa còn lại những gì buổi tối để quên: một dải giấy, một bánh xe bằng bìa và một nắm đậu khô. Trong tất cả những cách ghép cặp này, cách nào bạn tự tay làm được, sao cho thứ nào cũng thật sự về đến nhà?

## Bí mật toán học

> **Một chiều.** Giả sử quy tắc $f$ đưa mỗi phần tử của danh sách $A$ đến một phần tử của danh sách $B$. Nếu hai phần tử khác nhau luôn cho hai kết quả khác nhau thì $f$ là một **đơn ánh**, và khi ấy $|A|\le|B|$. Nếu ngoài ra còn có phần tử của $B$ không là kết quả của phần tử nào trong $A$ thì $|A|<|B|$.
>
> **Các cặp đôi.** Cho $n\ge1$ cặp đôi đứng thành hàng theo mọi thứ tự có thể. Số hàng có ít nhất một cặp đứng sát bên nhau nhiều hơn số hàng không có cặp nào đứng sát bên nhau.

Cách đọc các ký hiệu: $|A|$ là số phần tử của danh sách $A$. Trong truyện này $A$ gồm những hàng không có cặp nào đứng sát nhau, $B$ gồm những hàng có ít nhất một cặp, còn $f$ là chuyến đi. Nhờ có lối về, ta biết $f$ là đơn ánh. Với $n\ge2$, hàng nào có hai cặp đứng sát nhau thì không là kết quả của hàng nào. Với $n=1$ thì danh sách $A$ trống, còn $B$ có hai hàng. Ngược lại, nếu mọi phần tử của $B$ đều là kết quả của phần tử nào đó trong $A$ thì $|A|\ge|B|$, và một quy tắc như thế gọi là **toàn ánh**. Quy tắc vừa là đơn ánh vừa là toàn ánh chính là song ánh ở truyện 7.1. Nếu mỗi phần tử của $B$ là kết quả của đúng $k$ phần tử trong $A$ thì $|A|=k\cdot|B|$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Một cặp thì chưa đủ | Một nửa, rồi một phần ba | Thấy rằng đếm một phần thì chưa kết luận được |
| Chuyến đi | M bước sang chỗ m | Biến hàng không có cặp nào thành hàng có một cặp |
| Quay về | Người bên trái về chỗ đầu tiên | Chứng tỏ hàng khác nhau thì vẫn khác nhau |
| Chiếc ghế trống | M m G g | Đổi "ít nhất bằng" thành "nhiều hơn" |
| Dồn hết về hai hàng | Mười hai em một ghế | Biết khi nào chuyến đi không nói lên điều gì |

## Thử nghĩ xem

1. Hàng g m G M thành hàng nào sau chuyến đi? Còn hàng G K m M g k đến từ hàng nào?
2. Có người đổi quy tắc: người đứng đầu đến đứng ngay **sau** bạn mình. Lời chứng minh còn đúng không?
3. Với ba cặp đôi, 240 hàng có cặp đội mũ đứng sát nhau, 96 hàng có cả cặp đội mũ lẫn cặp đeo găng, và 48 hàng có cả ba cặp. Hãy dùng dấu cộng trừ của truyện 7.3 để tìm số hàng có ít nhất một cặp đứng sát nhau.

::: {.answers}
**Lời giải.** 1. Thành m g G M. Hàng thứ hai đến từ m G K M g k, vì m là người bên trái của cặp duy nhất đứng sát nhau. 2. Còn, gần như y nguyên. Sau chuyến đi có một cặp mới đứng sát nhau. Nếu trước đó có ai đứng sau người bạn thì bây giờ người ấy đứng sau người đi, và hai người này không phải một cặp. Vậy vẫn có đúng một cặp đứng sát nhau, và lần này người bên phải quay về chỗ đầu tiên. 3. $3\cdot240-3\cdot96+48=720-288+48=480$.
:::

## Ghi chú lịch sử

**Một câu hỏi từ Braunschweig.** Năm 1989, Olympic Toán học Quốc tế diễn ra ở Braunschweig, nước Đức. Bài thứ sáu xếp các số từ 1 đến $2n$ thành hàng và hỏi có hai số cạnh nhau nào hơn kém nhau đúng $n$ hay không. Phải chứng minh rằng số hàng có hai số như thế luôn nhiều hơn số hàng không có. Ở đó 1 và $n+1$ là một cặp đôi, 2 và $n+2$ cũng vậy.

*Nguồn: Đề thi Olympic Toán học Quốc tế lần thứ 30, 1989, imo-official.org.*

**Các số 0, 8, 240.** Bách khoa toàn thư trực tuyến về các dãy số nguyên có một trang về số cách để $n$ cặp đôi ngồi thành hàng mà không ai ngồi cạnh bạn mình. Dãy ấy bắt đầu bằng 1, 0, 8, 240 và 13 824. Số đầu tiên là khi không có cặp đôi nào: có đúng một cách để không xếp chỗ cho ai cả.

*Nguồn: The On-Line Encyclopedia of Integer Sequences, A007060.*
