---
title: Vừa đi vừa đánh số
form: 2
quote: "Hôm qua tôi là số 4, sáng nay tôi là số 5. Từ nay ai gọi gì tôi cũng không thưa."
by: "Một sợi dây ở võ đài tập, thứ hai từ trái sang"
---

"Hai, bốn, sáu", Magnus nằm ngửa mà đọc. Anh vừa ngồi dựa vào một cái cọc của võ đài tập, bây giờ thì cái cọc đang dựa vào anh. Anh nhấc nó khỏi ngực nhẹ như phủi một con ruồi, đọc ba tấm thẻ treo ở đó, rồi hỏi ai đã nghĩ ra chuyện này.

Bác thợ mộc nghĩ ra, mà biển cũng có phần. Gió mặn làm hỏng dây, nên dây phải giặt, và bác thợ mộc có hẳn một lịch giặt. Sợi dây nào cũng mang một tấm thẻ ghi số. Vào ngày số 2, bác tháo mọi sợi có số chia hết cho 2, bỏ vào chậu xà phòng, đến tối lại buộc lên. Ngày số 3 bác làm thế với các số chia hết cho 3, rồi tiếp tục như vậy cho đến số cuối cùng. Ngày số 1 thì bác ngủ.

Võ đài tập có bảy sợi dây và sáu cái cọc. Bốn góc là A, B, C, D. Ở giữa là E, để hai cặp có thể đấu cùng một lúc. Phía ngoài là F, cọc treo chuông. Luật như sau:

- Bảy sợi dây nhận các số từ 1 đến 7, mỗi số dùng một lần.
- Cọc còn đứng khi vẫn còn ít nhất một sợi dây buộc vào nó. Nếu mọi sợi của nó đều nằm trong chậu thì cọc đổ.
- Cọc chỉ có một sợi dây thì đã chôn trong đá, ở đây là cọc treo chuông. Không phải lo cho cọc ấy.

Phải treo thẻ thế nào để không ngày nào có cọc đổ?

![Hình 1. Bên trái là võ đài tập, bên phải là tấm lưới của nó. Chiều cao của cọc và tiếng chuông đã bỏ đi.](figs/01-vi.svg)

Bạn có thể lấy bút chì thử trước khi đọc tiếp. Tìm được một cách dùng cho cả những võ đài khác thì càng hay, vì bác thợ mộc trông coi mười chín cái, và có cái đến sáu mươi sợi dây.

## Chữa từng cọc một

Mấy tấm thẻ đầu tiên là do Oliver treo, rút được thẻ nào treo thẻ ấy: một sợi bên trái, một sợi bên phải, để không bên nào kêu ca. Kết quả là mỗi cọc nhận được:

| Cọc | Các số | Cả mấy sợi cùng ở trong chậu |
|:-:|:-:|---|
| A | 1, 2 | không ngày nào |
| B | 2, 4, 6 | ngày số 2 |
| C | 3, 4, 7 | không ngày nào |
| D | 1, 3, 5 | không ngày nào |
| E | 5, 6 | không ngày nào |
| F | 7 | đã chôn trong đá |

Chỉ một cọc hỏng, nên Oliver chữa cọc ấy. Cậu đổi chỗ thẻ 4 và thẻ 5. Bây giờ B có 2, 5, 6 và đã yên. Nhưng sợi dây trước đó mang số 5 còn buộc vào cả cọc E. E thành ra có 4 và 6, và đến ngày số 2 thì đổ. Magnus vừa chuyển sang dựa vào E, vì anh hết tin cọc B rồi.

![Hình 2. Ngày số 2. Bên trái là thẻ Oliver treo lúc đầu: cọc B đổ. Bên phải đã đổi chỗ 4 và 5: cọc E đổ. Dây đang ở trong chậu vẽ bằng nét đứt.](figs/02-vi.svg)

Đổi thêm một lần nữa, 6 với 7, thì mọi cọc đều đứng. Với bảy sợi dây, kiên nhẫn một chút là xong. Có 5040 cách treo bảy tấm thẻ, và máy tính đếm ra 2784 cách dùng được, tức là hơn một nửa. Nhưng sợi dây nào cũng buộc vào hai cọc, nên mỗi lần chữa lại có thể làm hỏng một cọc đang tốt. Với sáu mươi sợi, Oliver không nói được vì sao việc chữa phải có lúc kết thúc. Còn thiếu một lý do dùng được cho mọi cọc cùng một lúc.

## Sáu và bảy

Alice quay lại với mấy tấm thẻ đầu tiên. Khi ấy cọc E có 5 và 6, và ngày nào nó cũng đứng. Sợi số 5 chỉ giặt vào ngày số 5, sợi số 6 giặt vào các ngày số 2, 3 và 6. Hai sợi không bao giờ nằm chung chậu. Cô tìm những cặp khác cũng như vậy và thấy 6 với 7, 3 với 4, 1 với 2. Hai số liền nhau không bao giờ bị giặt cùng ngày.

Đây không phải chuyện may mắn của mấy số nhỏ. Giả sử cả hai số đều chia hết cho cùng một số $d$. Khi ấy khoảng cách giữa chúng cũng chia hết cho $d$, vì hai bội của $d$ luôn cách nhau một số nguyên lần $d$. Nhưng khoảng cách ở đây là 1, mà 1 chỉ chia hết cho 1. Vậy chỉ có thể là ngày số 1, và ngày ấy bác thợ mộc ngủ. Hai số không có ước chung nào ngoài 1 gọi là **nguyên tố cùng nhau**.

Với cả một cái cọc cũng vậy. Cọc đổ vào ngày số $d$ khi *mọi* số của nó đều chia hết cho $d$, như 2, 4, 6 đều chia hết cho 2. Vậy cọc đứng suốt mọi ngày khi các số của nó không có ước chung nào ngoài 1.

![Hình 3. Mỗi hàng là một ngày, ô tô màu là sợi dây đang ở trong chậu. Trong hai cột cạnh nhau, không hàng nào có cả hai ô tô màu.](figs/03-vi.svg)

Vậy cọc nào có hai số liền nhau thì cọc ấy yên. Các số còn lại trên cọc là gì cũng được. Chỉ cần cho mỗi cọc một cặp như thế, một lần là đủ. Nhưng ai làm được việc ấy, khi năm cọc đều đòi một cặp mà tấm thẻ nào cũng thuộc về hai cọc?

## Magnus đi dạo

Magnus dựng lại cọc B xong thì muốn ngắm võ đài từ trên cao. Anh cầm nắm thẻ trong tay, gài bút chì vào ria mép rồi trèo lên ở cọc A. Anh bước đến đâu, dây võng xuống tận sàn đến đó, hai cọc hai bên cũng hơi cúi đầu. Đi hết một sợi, anh treo lên sợi ấy tấm thẻ tiếp theo.

- Ở mỗi cọc, anh chọn một sợi bất kỳ chưa có số, và sợi ấy nhận số tiếp theo.
- Nếu ở cọc đang đứng không còn sợi nào như vậy, anh trèo xuống. Rồi anh trèo lên lại ở một cọc mình từng đi qua và vẫn còn dây chưa có số. Mỗi lần từ lúc trèo lên đến lúc trèo xuống gọi là một *chặng*.

Từ A anh sang B, sang C, sang D rồi về A, các sợi dây nhận 1, 2, 3, 4. Ở A hết dây. Anh trèo lên ở B, sang E rồi tới D, đó là 5 và 6. Sau cùng anh trèo lên ở C và đi ra chỗ cái chuông, đó là 7.

![Hình 4. Ba chặng đi của Magnus. Dây mới đi vẽ đậm, có mũi tên. Ô vuông nhỏ là chỗ anh trèo lên.](figs/04-vi.svg)

| Cọc | Các số | Vì sao cọc đứng |
|:-:|:-:|---|
| A | 1, 4 | có số 1 |
| B | 1, 2, 5 | 1 và 2 |
| C | 2, 3, 7 | 2 và 3 |
| D | 3, 4, 6 | 3 và 4 |
| E | 5, 6 | 5 và 6 |
| F | 7 | đã chôn trong đá |

Bác thợ mộc lay thử từng cọc. Rồi bác hỏi lần này có phải lại là may không. Alice mời bác chọn một võ đài bất kỳ, miễn là nó liền một mảnh, nghĩa là từ cọc nào cũng lần theo dây mà đến được mọi cọc khác. Trong đó bác chọn một cọc bất kỳ có từ hai sợi dây trở lên, và xem chuyện gì xảy ra ở cọc ấy *lần đầu tiên*. Magnus đến bằng một sợi dây, sợi ấy nhận một số, gọi là $j$. Anh chưa từng tới cọc này, nên các sợi khác của nó đều chưa có số. Vậy chắc chắn có dây cho anh đi tiếp, và sợi đó nhận số $j+1$. Cọc đã có cặp số của mình. Về sau ở cọc ấy có gì xảy ra cũng không sao nữa.

Chỉ một cọc không nhận được cặp số theo cách này, đó là cọc nơi mọi việc bắt đầu. Không ai đến đó bằng sợi dây nào cả. Nhưng sợi đầu tiên của nó mang số 1, mà số 1 thì không bao giờ phải giặt.

![Hình 5. Bên trái là cọc Magnus đến lần đầu: vào bằng số j, ra bằng số j + 1. Bên phải là cọc nơi anh bắt đầu: nó có số 1.](figs/05-vi.svg)

Còn một điều phải hỏi. Cuối cùng có phải sợi nào cũng được đánh số không? Giả sử có một sợi chưa có số. Võ đài liền một mảnh, nên từ một cọc Magnus đã qua, bạn lần theo dây mà đi đến sợi ấy được. Trên đường, hãy dừng lại ngay khi gặp sợi dây đầu tiên chưa có số: nó buộc vào một cọc anh đã qua. Ở đó anh lại trèo lên được. Vậy anh chỉ dừng khi mọi sợi đều có thẻ, và chẳng phải đổi chỗ lần nào.

::: {.verse}
**Magnus nói trên dây**

| Đi xong một sợi dây dài,
|     Treo ngay một thẻ, đếm hoài không sai.
| Tới đây bằng sợi thứ hai,
|     Thì chân sẽ bước ra ngoài bằng ba.
|
| Riêng nơi cất bước đi xa,
|     Chẳng cần cặp số vẫn là đứng yên:
| Có dây số một đầu tiên,
|     Không ngày nào giặt, buộc liền quanh năm.
:::

## Đi một mạch

Oliver cho rằng người đi dây giỏi thì chỉ trèo lên một lần và trèo xuống một lần. Cậu cược chậu bát rằng Magnus đi một mạch hết được võ đài tập, mỗi sợi dây đúng một lần, nếu chọn đường khéo hơn.

Alice đếm xem một chặng đi làm gì ở mỗi cọc. Mỗi lần đi ngang qua một cọc, Magnus dùng hai sợi dây, một sợi để đến và một sợi để đi. Vậy cọc nào không phải chỗ bắt đầu hay chỗ kết thúc thì phải có số dây chẵn, nếu anh muốn dùng hết dây của nó. Một chặng có một chỗ bắt đầu và một chỗ kết thúc, nên nhiều nhất hai cọc có số dây lẻ. Bây giờ xem võ đài tập: A có 2 sợi, B có 3, C có 3, D có 3, E có 2 và F có 1. Bốn cọc lẻ. Một chặng thì không đi hết được, dù chọn đường khéo đến mấy. Một số là chẵn hay lẻ, người ta gọi đó là **tính chẵn lẻ** của nó. Ở D1, Chương 10, cũng vì chẵn lẻ mà không ai đi hết được những cây cầu.

Hai chặng thì có hai chỗ bắt đầu và hai chỗ kết thúc. Vậy phép đếm không cấm đi hai chặng, nhưng cũng không hứa là đi được. Phải tìm ra mới biết. Magnus trèo lên ở cái chuông và đi F, C, B, A, D, E, B. Rồi anh đi từ C sang D. Cách đánh số này cũng tốt, vì chặng thứ hai bắt đầu ở một cọc anh đã qua. Oliver vớt bánh xà phòng trong chậu giặt, mang sang chậu bát.

![Hình 6. Bên trái là số dây ở mỗi cọc, có bốn cọc lẻ. Bên phải: hai chặng là đủ, chặng đầu mang các số từ 1 đến 6, chặng sau mang số 7.](figs/06-vi.svg)

## Khi võ đài rời làm đôi

Ta nghĩ đến một chuyến đi khi phải dùng hết mọi sợi dây, mà câu hỏi lại là những gì gặp nhau ở mỗi cọc. Chuyến đi xếp thứ tự cho các sợi dây, và ở mỗi cọc nó tạo thành từng cặp: một vào, một ra.

Nhưng dây nối đến đâu thì chỉ đi được đến đó. Ở góc nhà có hai võ đài tam giác nhỏ cho trẻ con, giữa hai cái không có sợi dây nào: sáu sợi dây, sáu cái cọc. Magnus đi một vòng quanh cái thứ nhất, treo 1, 2 và 3. Sau đó anh buộc phải trèo lên ở một cọc chưa từng tới. Anh đi quanh cái thứ hai, treo 4, 5 và 6. Cọc nơi anh trèo lên nhận 4 và 6, và đến ngày số 2 thì đổ.

![Hình 7. Hai tam giác không nối với nhau, vào ngày số 2. Dây 2, 4 và 6 ở trong chậu, cọc nơi dây 4 gặp dây 6 đổ.](figs/07-vi.svg)

Người khác có làm khéo hơn được không? Không. Trong một tam giác, hai sợi dây nào cũng gặp nhau ở một cọc, và cọc ấy không có sợi nào khác. Vậy trong ba sợi 2, 4, 6, những sợi phải giặt vào ngày số 2, mỗi tam giác chỉ chứa được một. Nhưng có tới ba sợi mà chỉ có hai tam giác. Ở đây không có cách treo thẻ nào tốt cả. Bác thợ mộc nghĩ một lát rồi buộc sợi thứ bảy từ tam giác này sang tam giác kia. Thế là thành một võ đài liền, và Magnus lại đi dạo.

## Con đường đã đi

![Hình 8. Từ cái cọc bị đổ đến hai tam giác.](figs/08-vi.svg)

Lịch giặt bây giờ treo cạnh chậu, bên dưới có ai viết thêm:

::: {.verse}
**Ngày giặt dây**

| Dây chẵn nằm trong chậu,
|     Dây lẻ giữ võ đài.
| Mai số ba, số sáu
|     Lại tắm một buổi dài.
|
| Hai số liền nhau đó
|     Chẳng tắm chung một ngày.
| Gió to hay sóng lớn,
|     Cọc cũng chẳng lung lay.
:::

Buổi tối, giáo sư Abel ngồi bên mép võ đài, đặt hai lá bài xuống sàn, lá này trước, lá kia sau. Ông bảo với một cái cọc thì 6 trước 7 hay 7 trước 6 cũng thế cả. Với người đang đọc thì khác. Magnus cũng cầm lấy hai lá, đổi chỗ chúng một lần rồi nhìn Alice, như thể vừa kể cho cô nghe một điều gì. Thứ tự của hai vật có nói được vật thứ ba là gì không?

## Bí mật toán học

> **Hai số liền nhau:** $\gcd(k,k+1)=1$, vì ước chung của hai số cũng là ước của hiệu, mà hiệu bằng 1.
>
> **Định lý:** có thể đánh số $m$ cạnh của một đồ thị liên thông bằng $1,2,\dots,m$ sao cho ở mỗi đỉnh có từ hai cạnh trở lên, các số không có ước chung nào ngoài 1.
>
> **Cách làm:** đi theo những cạnh chưa có số và đếm tiếp. Khi hết đường, bắt đầu lại ở một đỉnh đã qua mà vẫn còn cạnh chưa có số.
>
> **Đi một mạch qua mọi cạnh, mỗi cạnh một lần:** chỉ có thể nếu nhiều nhất hai đỉnh có bậc lẻ.

Ở đây $\gcd$ là ước chung lớn nhất, ở trường thường viết là ƯCLN. Vậy $\gcd(6,7)=1$ nghĩa là 6 và 7 nguyên tố cùng nhau. Liên thông nghĩa là từ đỉnh nào cũng đi theo các cạnh mà đến được mọi đỉnh khác. Định lý nói rằng có cách đánh số, còn chuyến đi thì tìm ra cách ấy.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| 6 và 7 | Hai cột không có hàng chung | Một cặp số lúc nào cũng tốt |
| Vào bằng $j$, ra bằng $j+1$ | Magnus trên dây | Cho mỗi cọc một cặp số |
| Lần đầu ghé qua | Cây bút chì gài ở ria mép | Một lúc ấy đủ cho cả chứng minh |
| Chỗ bắt đầu | Số 1 không phải giặt | Cọc duy nhất cần lý do riêng |
| Liền một mảnh | Hai tam giác cho trẻ con | Thấy chuyến đi dừng ở đâu |
| Chẵn và lẻ | Bốn cọc lẻ, hai chặng | Biết phải trèo lên mấy lần |

## Thử nghĩ xem

1. Magnus bắt đầu ở E, đi sang B, sang A, sang D rồi về E. Bây giờ anh có thể trèo lên ở đâu? Hãy đánh số cho xong.
2. Một võ đài có ba cọc và ba sợi dây phải dùng các thẻ 2, 3, 4, vì thẻ số 1 bị mất. Có cách treo nào tốt không?
3. Ở một võ đài khác, cọc nào cũng có số dây chẵn. Magnus đi đến khi hết đường. Anh trèo xuống ở cọc nào?

::: {.answers}
**Lời giải.** 1. Các sợi EB, BA, AD, DE mang số 1, 2, 3, 4. Dây chưa có số còn ở B, C và D, trong đó B và D là cọc đã qua. Từ B anh sang C với số 5, rồi sang D với số 6, và hết đường. Sau đó anh đi từ C ra cái chuông với số 7. 2. Không. Hai sợi nào cũng gặp nhau ở một cọc không có sợi khác, mà 2 và 4 đều phải giặt vào ngày số 2. Lý do trong truyện hỏng ở cọc đầu tiên: không có số 1 thì không gì giữ nó. 3. Ở chính cọc anh bắt đầu. Khi anh vừa đến một cọc khác, số dây đã dùng ở đó là lẻ: mỗi lần ghé trước là hai sợi, lần này thêm một. Số dây của cọc là chẵn, nên vẫn còn một sợi cho anh đi tiếp.
:::

## Ghi chú lịch sử

**Đoạn văn trong ngoặc.** Ngày 18 tháng 7 năm 1991, câu hỏi của truyện này đứng đầu đề thi ngày thứ hai của kỳ thi Olympic Toán học Quốc tế lần thứ 32. Học sinh có bốn tiếng rưỡi cho ba bài. Ngay dưới bài toán có một đoạn dài đặt trong ngoặc, giải thích đồ thị là gì, đỉnh và cạnh là gì, thế nào là liên thông. Vậy thí sinh không cần biết trước lý thuyết đồ thị. Đề bài yêu cầu chứng minh rằng có thể đánh số được. Trong đề không có chữ nào khuyên người ta nên đi dạo.

*Nguồn: Olympic Toán học Quốc tế lần thứ 32, 1991, đề tiếng Anh, ngày thứ hai, imo-official.org.*
