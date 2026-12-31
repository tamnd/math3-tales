---
title: Cây cầu bắc từ bờ bên kia
form: 2
quote: "Tôi đi đường tắt. Vì thế tôi đến muộn."
by: "Bác lái đò, trong sổ lưu bút của khách"
---

Đò qua hẻm núi là một cái giỏ treo trên dây, chở được một người hoặc hai con mèo. Sang ngày thứ ba ở hẻm núi, Alice trèo vào giỏ, vì cô hết chịu nổi cái căn bậc hai kia rồi. Oliver thì vẫn cầm nó trên tay. Người ta cho biết $n^2$ là số chẵn, tức là $n^2=2k$, và cậu muốn biết $n$ có chẵn không. Thế là cậu khai căn, được $n=\sqrt{2k}$. Cậu xoay nó sang bên này, lật nó sang bên kia. Chẳng phía nào có tay cầm.

Nhìn từ trong giỏ, mọi thứ khác hẳn. Alice đung đưa trên mặt sông, sau lưng là bờ bên này, trước mặt là bờ bên kia, và có một ý nghĩ cứ bám lấy cô. Cây cầu nào cũng có hai đầu. Khi cầu đã xong, chẳng ai nhìn mà biết được người thợ bắt đầu từ đầu nào.

Cô bước ra ở bờ bên kia và nhặt một tấm ván. Nhưng khi chưa chứng minh được gì thì ở bờ ấy có sẵn cái gì để mà đứng? Và nếu bắt đầu từ bên ấy thì có còn là cây cầu cũ không?

![Hình 1. Alice ngồi giỏ sang bờ bên kia. Bên này là điều đã cho, bên kia là điều cần có.](figs/01-vi.svg)

## Mặt cầu khô mách điều gì?

Nửa đầu câu trả lời nằm trong cuốn sổ của bác Ponver, treo trên một cái đinh ở ngay đó. Sáng nào bác cũng ghi đêm qua trời có mưa hay không, mà ban đêm thì bác ngủ. Bác chỉ ngó qua cửa sổ xem mặt cầu. Cầu không có mái che, và đã mưa thì ván còn ướt đến sáng. Thế nên có một điều chắc chắn: *nếu trời mưa thì mặt cầu ướt.* Có một sáng mặt cầu khô. Bác bèn ghi: không mưa.

::: {.verse}
**Mặt cầu khô**

| Cả đêm tôi ngủ kỹ,
| Chẳng ra ngó trời mây.
| Sáng dậy, cầu khô ráo:
| Không mưa giọt nào đây!
|
| Cầu mà ướt thì chịu,
| Lý do có tới hai:
| Đêm qua mưa rơi xuống,
| Hoặc xô nước của ai.
:::

Bác đã cầm câu nói của mình và đi ngược từ cuối lên đầu: *nếu mặt cầu khô thì trời không mưa.* Đó vẫn là câu cũ hay đã là một câu mới? Muốn biết thì hỏi xem mỗi câu cấm điều gì. Một đêm chỉ có thể rơi vào một trong bốn kiểu.

| Đêm ấy | "Nếu trời mưa thì mặt cầu ướt" | "Nếu mặt cầu khô thì trời không mưa" | "Nếu mặt cầu ướt thì trời mưa" |
|---|---|---|---|
| Mưa, cầu ướt | có thể | có thể | có thể |
| Mưa, cầu khô | **bị cấm** | **bị cấm** | có thể |
| Không mưa, cầu ướt | có thể | có thể | **bị cấm** |
| Không mưa, cầu khô | có thể | có thể | có thể |

Hai câu đầu cùng cấm một kiểu đêm và không cấm kiểu nào khác: đêm trời mưa mà mặt cầu vẫn khô. Bởi thế ai chứng minh được một câu là đã chứng minh được câu còn lại, không tốn thêm cái đinh nào. Câu thứ hai gọi là **mệnh đề phản đảo** của câu thứ nhất. Muốn có nó, ta đặt chữ "không" trước cả hai vế rồi cho hai vế đổi chỗ.

Cột cuối thì lại là chuyện khác. Cột ấy cấm một kiểu đêm mà tuần nào cũng có, vì chiều tối thứ bảy bác Ponver xách nước cọ cầu. "Nếu mặt cầu ướt thì trời mưa" là **mệnh đề đảo**. Vẫn những từ ấy, xếp ngược lại, không có chữ "không", và nó có thể sai trong khi câu đầu vẫn đúng.

![Hình 2. Bốn kiểu đêm. Hai câu đầu cùng gạch một kiểu. Mệnh đề đảo gạch một kiểu khác, mà kiểu ấy có thật.](figs/02-vi.svg)

## Bắt đầu từ chữ "không"

Bây giờ thì Alice đã biết ở bờ bên kia có sẵn cái gì. Đơn đặt hàng là: *nếu $n^2$ chẵn thì $n$ chẵn.* Bờ bên này là "$n^2$ chẵn". Bờ bên kia là "$n$ chẵn". Cô được bắt đầu từ bờ kia, miễn là *phủ định* điều viết ở bờ ấy, rồi đi đến *phủ định* của điều viết ở bờ này:

*Nếu $n$ không chẵn thì $n^2$ không chẵn.*

Oliver gọi với sang rằng làm thế chẳng ích gì, vì trước chỉ có một điều chưa biết, bây giờ thành hai. Nhưng hãy xem dùng được chúng vào việc gì. Từ "$n^2$ chẵn", cậu chỉ rút ra được cái căn bậc hai, nhẵn thín như quả cầu. Còn một số $n$ không chẵn thì lẻ, tức là $n=2k+1$, mà cái ấy thì đem bình phương lên được. Mà việc đó hai bạn đã làm rồi, bên khay bánh ở 3.2: bình phương của một số lẻ là số lẻ.

| Cạnh $n$ | Số tấm lát $n^2$ | $n^2$ chẵn? | $n$ chẵn? |
|---:|---:|---|---|
| 3 | 9 | không | không |
| 4 | 16 | có | có |
| 5 | 25 | không | không |
| 6 | 36 | có | có |
| 11 | 121 | không | không |
| 12 | 144 | có | có |

Bảng chỉ để ngắm cho quen mắt. Cây cầu thì đây, gồm ba tấm ván:

1. Cho $n$ là số nguyên không chẵn. Vậy $n$ lẻ.
2. Bình phương của một số lẻ là số lẻ (3.2). Vậy $n^2$ lẻ.
3. Vậy $n^2$ không chẵn.

Đó là "nếu không Q thì không P", và có nó thì cũng như có "nếu P thì Q". Cách làm này gọi là **chứng minh bằng phản đảo**. Thế là hình vuông có số ô chẵn thì cạnh cũng chẵn, và mặt sàn kia dựng được. Bác Ponver ngồi giỏ sang, cái giỏ rên lên, rồi bác cầm bút chì đi dọc ba tấm ván. Đến tấm đầu tiên bác dừng lại, môi mấp máy. Đúng lúc ấy chuông gọi ăn súp vang lên, và bác quên mất mình định nói gì.

![Hình 3. Ở mỗi bờ, hàng trên là điều ghi trong đơn, hàng dưới là phủ định của nó. Alice bắt đầu từ bên phải, nên ba tấm ván đọc từ phải sang trái.](figs/03-vi.svg)

## Cầu tốt, sai bờ

Oliver cũng không ngồi không. Trong lúc Alice ở bên kia, cậu dựng một cây cầu khác, và cậu hãnh diện vì chỉ tốn đúng một hàng. Cho $n$ chẵn, tức là $n=2k$. Khi đó

$$n^2=4k^2=2(2k^2),$$

vậy $n^2$ chẵn. Bước nào cũng đúng. Bác Ponver đi qua, ván không kêu một tiếng. Sang đến nơi bác nhìn quanh, rồi hỏi mặt sàn của người ta đâu.

Oliver đã chứng minh: *nếu $n$ chẵn thì $n^2$ chẵn.* Đó là mệnh đề đảo của đơn đặt hàng. Người thợ lát sàn biết $n^2$ chẵn, và anh ta đang đứng ở đầu bên kia. Với anh ta, cây cầu này bắt đầu nhầm chỗ, mà lại chỉ đi được một chiều.

Nhưng cây cầu của cậu không phí. Ở đây mệnh đề đảo cũng đúng, thế là có đủ cả hai chiều: Oliver đi từ $n$ đến $n^2$, Alice đi từ $n^2$ về $n$. Khi đã có cả hai, ta được phép nói "$n$ chẵn **khi và chỉ khi** $n^2$ chẵn". Lần nào nói thế cũng phải trả bằng hai cây cầu.

Còn nói chung thì chớ tin vào đường về. Số nào là bội của $4$ thì chẵn. Đường về thì sai: $6$ chẵn mà không phải bội của $4$.

![Hình 4. Cầu của Oliver và cầu của Alice. Mỗi cây đi một chiều, gộp lại mới đỡ được "khi và chỉ khi".](figs/04-vi.svg)

## Hai sợi dây

Buổi chiều có một khoảng trống $2$ mét, phải chăng bằng hai sợi dây nối vào nhau. (Nút buộc nhỏ quá nên không ai tính.) Nếu dây đủ dài thì ít nhất một sợi phải dài từ $1$ mét trở lên. Nghe vậy ai cũng gật. Nhưng điều ấy nằm trên cái gì? Gọi hai độ dài là $x$ và $y$. Đã cho $x+y\ge2$. Cần có "$x\ge1$ hoặc $y\ge1$".

Đi từ bờ bên này thì không biết bắt đầu ra sao, vì có ai biết trước sợi nào trong hai sợi là sợi dài đâu. Vậy sang bờ bên kia. Câu *phủ định* của "$x\ge1$ hoặc $y\ge1$" là gì? Oliver đáp ngay: "Có một sợi ngắn hơn $1$ mét." Nghe rất phải. Nhưng thử lấy hai sợi $0{,}5$ mét và $1{,}6$ mét xem. Có một sợi ngắn hơn $1$ mét, vậy mà điều cần có vẫn đúng, vì sợi kia dài. Một câu và phủ định của nó thì luôn có đúng một câu đúng, không bao giờ cùng đúng, cũng không bao giờ cùng sai. Vậy câu của Oliver chưa phải là phủ định.

"Ít nhất một sợi dài" chỉ hỏng khi *không sợi nào* dài. Gặp chữ "không", chữ "hoặc" hóa thành chữ "và":

*Không phải ($x\ge1$ hoặc $y\ge1$)* chính là *$x<1$ và $y<1$.*

Thế lại hóa hay: bây giờ trong tay có những hai thứ để dùng. Cả hai sợi đều ngắn hơn $1$ mét. Nối lại thì ngắn hơn $1+1=2$ mét, nên $x+y\ge2$ là sai, và dây không tới được bờ.

![Hình 5. Nếu cả hai sợi đều ngắn hơn 1 mét thì còn một khoảng hở. Vậy khi không hở thì có một sợi dài từ 1 mét trở lên.](figs/05-vi.svg)

Khi nào nên leo vào giỏ? Bác Ponver đã sơn một cái bảng nhỏ lên thành giỏ.

| Bạn thấy gì | Vì sao sang bờ kia thì dễ hơn |
|---|---|
| Điều đã cho không có chỗ nắm, như "$n^2$ chẵn" | "$n$ lẻ" là một đẳng thức dùng được |
| Điều cần có chứa chữ "hoặc" | Gặp chữ "không", nó hóa thành chữ "và", và cho ta hai thứ |
| Điều cần có chứa chữ "không", như "$n$ không chẵn" | Ở bờ kia có "$n$ chẵn", mà đó là một đẳng thức |

Cách này không giúp được gì nếu phủ định của điều cần có cũng khó dùng như điều đã cho. Và sẽ chẳng còn là chứng minh nữa nếu quên mất một trong hai chữ "không", hoặc quên cho hai vế đổi chỗ.

## Con đường đã đi

![Hình 6. Đơn đặt hàng nằm trên cái gì. Chân trái là công việc, chân phải là quy tắc cho phép bắt đầu từ bờ bên kia.](figs/06-vi.svg)

Alice đi bộ về trên ba tấm ván, và ai nhìn cô cũng không thể biết chúng được đặt từ đầu bên kia. Cái giỏ đung đưa trở về, chẳng chở ai, trên thành giỏ có mấy hàng chữ:

::: {.verse}
**Từ bờ bên kia**

| Bờ này trơn nhẵn khó leo,
| Thì sang bờ nọ, dựng theo đường về.
| Nhớ câu phủ định hai bề,
| Vẫn cây cầu ấy, chẳng hề khác đâu.
| Chớ đem đảo ngược hai đầu,
| Đảo ra là một cây cầu khác xa.
:::

Cạnh trạm thu phí có một cái khung hình vuông lung lay, mỗi cạnh dài đúng $1$ mét. Khung cần một thanh dầm nối từ góc này sang góc đối diện. Bác Ponver có cái cưa cắt được mọi độ dài viết được thành phân số, và bác bảo chưa đơn hàng nào làm khó được nó. Thanh dầm này phải có độ dài mà bình phương lên thì bằng $2$. Oliver thử $\tfrac75$, hụt một sợi tóc. Cậu thử $\tfrac{17}{12}$, thừa một sợi tóc. Cậu còn phải thử bao nhiêu phân số nữa?

## Bí mật toán học

> **Mệnh đề phản đảo** của "nếu P thì Q" là "nếu không Q thì không P". Hai mệnh đề ấy **tương đương**: cùng đúng hoặc cùng sai. Muốn chứng minh câu thứ nhất, ta có thể chứng minh câu thứ hai.
>
> $$(P\Rightarrow Q)\iff(\lnot Q\Rightarrow\lnot P)$$
>
> **Định lý.** Cho $n$ là số nguyên. Nếu $n^2$ chẵn thì $n$ chẵn.
>
> **Quy tắc cho chữ "hoặc".** "Không phải (A hoặc B)" nghĩa là "không A, và không B".

Cách đọc: dấu $\Rightarrow$ đọc là "kéo theo", dấu $\lnot$ đọc là "không". Dấu $\iff$ đọc là "khi và chỉ khi". Cả ba đã có ở Chương 1. Lý do chính là bảng bốn kiểu đêm: cả hai câu chỉ sai khi P đúng mà Q sai.

Có ba câu trông như họ hàng của "nếu P thì Q", và chỉ một câu thật sự là nó.

| Câu | Tên gọi | Có giống câu đầu không? |
|---|---|---|
| Nếu không Q thì không P | mệnh đề phản đảo | có, luôn luôn |
| Nếu Q thì P | mệnh đề đảo | không, cần chứng minh riêng |
| Nếu không P thì không Q | mệnh đề phản | không, chỉ đúng khi mệnh đề đảo đúng |

Với chuyện mưa, câu cuối nói: "nếu trời không mưa thì mặt cầu không ướt." Hôm thứ bảy có xô nước làm nó sai, và cũng hôm ấy làm mệnh đề đảo sai. Chẳng phải tình cờ, vì mệnh đề phản chính là phản đảo của mệnh đề đảo.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mệnh đề phản đảo | Mặt cầu khô nghĩa là không mưa | Bắt đầu từ bờ bên kia |
| Mệnh đề đảo | Mặt cầu ướt và xô nước của bác Ponver | Biết điều gì vẫn chưa được chứng minh |
| Khi và chỉ khi | Hai cây cầu, mỗi cây một chiều | Đi được và về được |
| Bình phương chẵn thì cạnh chẵn | Mặt sàn chia được thành từng đôi | Đi từ $n^2$ về $n$ |
| "Không phải (A hoặc B)" | Không sợi dây nào dài | Có hai thứ để dùng |

## Thử nghĩ xem

1. Hãy nói mệnh đề phản đảo của "nếu có người trong giỏ thì dây căng". Rồi nói mệnh đề đảo. Nếu câu ban đầu đúng thì bạn tin câu nào trong hai câu ấy?
2. "Nếu $n^2$ là bội của $4$ thì $n$ là bội của $4$." Câu này trông giống định lý của truyện. Nó có đúng không?
3. Ba cái giỏ đựng tất cả $100$ quả táo. Hãy chứng minh rằng có một giỏ đựng ít nhất $34$ quả.

::: {.answers}
**Lời giải.** 1. Mệnh đề phản đảo: nếu dây không căng thì không có ai trong giỏ. Câu này chắc chắn ngang với câu ban đầu. Mệnh đề đảo: nếu dây căng thì có người trong giỏ. Câu này có thể sai, vì trong giỏ có khi toàn là ván. 2. Không. Với $n=2$ thì bình phương là $4$, một bội của $4$, còn $2$ thì không phải. Với $6$ và $36$ cũng vậy. 3. Đi từ bờ bên kia: giả sử không giỏ nào đựng từ $34$ quả trở lên. Khi đó mỗi giỏ có nhiều nhất $33$ quả, cả ba giỏ có nhiều nhất $99$ quả. Vậy không phải là $100$.
:::

## Ghi chú lịch sử

**Con chó chẳng làm gì cả.** Trong truyện "Silver Blaze" của Arthur Conan Doyle, một con ngựa đua nổi tiếng bị dắt khỏi chuồng giữa đêm. Hai cậu giữ ngựa ngủ trên gác xép, và trong chuồng có một con chó. Sherlock Holmes nhắc đến chuyện lạ về con chó trong đêm ấy. Viên thanh tra đáp rằng đêm ấy con chó có làm gì đâu, và Holmes bảo chuyện lạ chính là ở đó. Có người vào chuồng dắt ngựa ra, mà chó không sủa đủ to để đánh thức hai cậu kia. Vậy người khách nửa đêm là người con chó quen rõ. Đây đúng là chuyện mặt cầu khô: nếu người lạ vào thì chó sủa. Chó không sủa, vậy không phải người lạ.

*Nguồn: Arthur Conan Doyle, "The Memoirs of Sherlock Holmes", Project Gutenberg, sách số 834.*

**Đường hầm đào từ hai đầu.** Trên đảo Samos của Hy Lạp có một đường hầm dẫn nước từ thế kỷ thứ sáu trước Công nguyên. Hầm dài $1036$ mét, xuyên qua một quả núi đá vôi. Hai đội thợ đào từ hai phía và gặp nhau ở giữa, chỉ lệch một chút. Không có văn bản nào kể người xưa giữ hướng bằng cách nào, và người ta đã tranh luận chuyện này từ lâu.

*Nguồn: Tom M. Apostol, "The Tunnel of Samos", Engineering and Science, số 1, 2004, Viện Công nghệ California.*
