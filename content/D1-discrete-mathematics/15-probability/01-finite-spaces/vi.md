---
title: Mỗi buổi sáng một trọng lượng
form: 2
quote: "Chủ nhật nào tôi cũng quyết định thời tiết. Nghề này tôi chưa học ngày nào."
by: "Con xúc xắc đỏ"
---

Ngài thị trưởng muốn câu trả lời gói gọn trong một chữ, và để tiện đựng chữ ấy, ngài gửi kèm một chiếc phong bì dán sẵn tem. Thứ Bảy này, như mọi năm, cả thành phố sẽ ăn sáng trên cây cầu dài nhất, với sáu trăm chiếc ghế, bốn trăm quả trứng và một đội kèn đồng. *Thứ Bảy có mưa không?* ngài viết. *Có hay không, xin trả lời ngay.*

Hôm ấy là thứ Hai, và lá thư nằm trên bàn bếp của trạm thời tiết, trên ngọn đồi phía sau thành phố. Bác giữ trạm thời tiết, một phụ nữ quen nói thật, đi quanh cái bàn. Nếu bác viết "không" mà trời mưa, sáu trăm người sẽ ngồi ướt sũng trên cầu và nhớ đến bác. Nếu bác viết "có" mà trời nắng, họ sẽ ngồi nhà và cũng nhớ đến bác. Mà viết chữ nào thì bác cũng nói dối, vì bác có biết đâu. Thế nên bác mời giáo sư Abel lên đồi, và ông dẫn theo Alice với Oliver.

Oliver thấy chuyện này chẳng có gì khó. "Trời hoặc mưa, hoặc không mưa," cậu nói. "Có hai khả năng, vậy mỗi bên một nửa."

"Thứ Bảy này, đàn vịt hoặc khiêng cây cầu đi mất, hoặc để nó nguyên chỗ cũ," bác giữ trạm nói. "Thế cũng mỗi bên một nửa à?"

Oliver nhìn cây cầu qua cửa sổ, rồi nhìn đàn vịt hồi lâu.

## Một ki-lô-gam buổi sáng

Có hai điều có thể xảy ra, nhưng một điều có thể nặng hơn điều kia rất nhiều. Bác giữ trạm có một cuốn sổ cho thấy như vậy. Cứ bảy giờ sáng, bác thò đầu ra cửa sổ rồi ghi một chữ: nắng, mây, sương hoặc mưa. Sáng nào có hai thứ cùng lúc thì bác ghi chữ đứng sau trong danh sách ấy, nên mỗi buổi sáng chỉ có một chữ. Đúng hôm thứ Hai đó, cuốn sổ đạt một con số tròn: một nghìn buổi sáng.

| Chữ | Số buổi sáng | Túi cát |
|---|---:|---:|
| nắng | 400 | 0,4 kg |
| mây | 300 | 0,3 kg |
| sương | 200 | 0,2 kg |
| mưa | 100 | 0,1 kg |
| **Tất cả** | **1000** | **1 kg** |

Alice đi lấy cát khô và cái cân nhà bếp. Mỗi buổi sáng trong sổ, cô bé cân ra một gam cát, rồi trút vào bốn chiếc túi, mỗi chữ một túi. Một nghìn gam là một ki-lô-gam, nên bốn túi cộng lại nặng vừa đúng một ki-lô-gam.

![Hình 1. Một ki-lô-gam cát chia thành bốn phần. Bề rộng của mỗi phần là trọng lượng của nó.](figs/01-vi.svg)

Những điều có thể xảy ra gọi là các **kết quả**. Phải đặt tên cho chúng sao cho sáng nào cũng khớp với một cái tên, và chỉ một mà thôi. Con số ghi trên túi là **trọng lượng** của kết quả ấy (sách khác có khi gọi là trọng số). Không trọng lượng nào nhỏ hơn $0$, và tất cả cộng lại bằng $1$. Một danh sách hữu hạn các kết quả có trọng lượng như thế là một **không gian xác suất hữu hạn**. Cái tên thì dài, mà ở đây nó chỉ là tên của cái kệ bếp để bốn túi cát. Trọng lượng của một kết quả cũng được gọi là **xác suất** của kết quả ấy.

Thế là bác giữ trạm đã có một con số cho ngài thị trưởng: xác suất trời mưa là $0{,}1$, tức một phần mười. Trước khi bỏ con số ấy vào phong bì, phải nói rõ hai điều. Phép đếm thì chính xác: một trăm buổi trong một nghìn buổi. Còn bảo rằng sáng thứ Bảy tới cũng chỉ là một buổi như các buổi trong sổ, như thể ta nhắm mắt bốc một gam cát trong cả ki-lô-gam, thì đó là một niềm tin. Vì niềm tin ấy, con số này chỉ là một ước lượng. Các quy tắc tính toán không cho biết trọng lượng từ đâu mà có. Chúng chỉ cho biết: đã nhận các trọng lượng ấy thì phải suy ra điều gì.

## Mỗi câu hỏi là một chiếc giỏ

Người ta không chỉ lo mưa. Sương cũng làm bánh mì ỉu. Bánh mì có bị ẩm không? Sáng nào có sương hoặc mưa thì câu trả lời là có, các buổi khác thì không. Vậy hãy bỏ hai túi ấy vào một chiếc giỏ rồi treo giỏ lên cân:

$$P(\text{ẩm})=0{,}2+0{,}1=0{,}3$$

Một câu hỏi mà mỗi kết quả đều trả lời được "có" hoặc "không" sẽ chọn ra một số kết quả. Tập hợp các kết quả được chọn gọi là một **biến cố**. Xác suất của biến cố là tổng trọng lượng của những kết quả nằm trong đó, và được viết bằng chữ $P$.

![Hình 2. Biến cố "bánh mì bị ẩm" chứa hai kết quả. Những túi còn trên kệ nặng bằng phần còn lại của một ki-lô-gam.](figs/02-vi.svg)

Chiếc giỏ rỗng nặng $0$: đó là câu hỏi mà chẳng buổi sáng nào trả lời "có". Chiếc giỏ đựng cả bốn túi nặng $1$. Còn túi nào không nằm trong giỏ thì vẫn ở trên kệ, nên xác suất bánh mì còn giòn là

$$P(\text{không ẩm})=1-0{,}3=0{,}7$$

Biến cố "không $A$" gọi là **biến cố đối** của $A$. Phép trừ nhỏ này rất đáng nhớ. Có khi trong giỏ là một trăm túi mà trên kệ chỉ có một, lúc ấy cân cái kệ đỡ mất công hơn nhiều.

## Bản dự báo ngày Chủ nhật

Chủ nhật, bác giữ trạm dậy muộn. Người giữ trạm đời trước đã lo sẵn việc này. Anh đưa sữa gieo hai con xúc xắc lên bậc cửa, một con đỏ và một con xanh, cộng hai số lại, rồi dò lời dự báo trên tấm bìa treo cạnh cửa. Tấm bìa có mười một dòng, từ $2$ đến $12$. Dòng $2$ ghi *tuyết*, dòng $7$ ghi *sương*, dòng $12$ ghi *mưa ếch*. Lời dự báo ấy được in lên tờ báo Chủ nhật, và suốt hai mươi năm, cả thành phố cứ thắc mắc sao tờ báo lắm sương đến thế.

Oliver đếm số dòng. Có mười một tổng, vậy cậu chia cho mỗi tổng một phần mười một. Nếu thế thì cứ khoảng mười một Chủ nhật lại có một lần mưa ếch trên mặt báo, và Alice nghĩ rằng chuyện ấy hẳn đã có người nhắc tới.

Cô bé bỏ tấm bìa sang một bên và bắt đầu từ hai con xúc xắc. Mỗi con là một khối lập phương, và nhìn hay sờ thì sáu mặt đều như nhau. Con đỏ chẳng hề để ý đến con xanh. Vậy có $6\cdot6=36$ cặp gồm một số đỏ và một số xanh, và không có lý do gì để cặp này nặng hơn cặp kia. Mỗi cặp nhận $\frac1{36}$. Đây cũng là một niềm tin, nhưng nó dựa vào hình dạng của khối lập phương chứ không dựa vào một nghìn buổi sáng.

![Hình 3. 36 cặp số của hai con xúc xắc, trong mỗi ô là tổng. Sáu ô có tổng bằng 7 được tô màu xanh.](figs/03-vi.svg)

Khi mọi trọng lượng bằng nhau thì chẳng cần cân, chỉ cần đếm. Với mỗi biến cố $A$,

$$P(A)=\frac{\text{số kết quả trong }A}{\text{số kết quả tất cả}}$$

Tổng $7$ nằm ở sáu ô, từ $1+6$ đến $6+1$, nên sương có xác suất $\frac6{36}=\frac16$. Tổng $12$ chỉ nằm ở một ô, nên mưa ếch có xác suất $\frac1{36}$.

| Tổng | 2 hoặc 12 | 3 hoặc 11 | 4 hoặc 10 | 5 hoặc 9 | 6 hoặc 8 | 7 |
|---|---:|---:|---:|---:|---:|---:|
| Số ô của mỗi tổng | 1 | 2 | 3 | 4 | 5 | 6 |

Oliver muốn tận mắt thấy, bèn gieo xúc xắc mười lần. Cậu được hai lần sương, không lần nào tuyết, và một lần mưa ếch. Chuyện đó chẳng chứng minh được gì cho ai. Trong mười lần gieo, gần như điều gì cũng có thể xảy ra, còn số ô thì đã đếm xong mà chẳng phải gieo lần nào.

![Hình 4. Trọng lượng của mười một tổng. Đường nét đứt là một phần mười một của Oliver.](figs/04-vi.svg)

Ai thích thì vẫn có thể lấy mười một tổng ấy làm kết quả. Chúng cũng là một không gian xác suất hữu hạn, với các trọng lượng trong Hình 4, cộng lại đúng $\frac{36}{36}$. Có điều các trọng lượng ấy không bằng nhau, nên không được đếm dòng. Chuyện "một nửa" lúc nãy cũng vậy. Oliver mới đếm tên, chưa hỏi mỗi tên nặng bao nhiêu.

::: {.verse}
**Dự báo ngày Chủ nhật**

| Sáng nay bác ngủ giường êm,
| Hai con xúc xắc ngoài thềm lo mưa.
| Đỏ xanh, một cú lăn bừa,
| Cộng nhau ra bảy, sương đưa khắp trời.
| Mười hai thì ếch rơi rơi,
| Ba mươi sáu cặp, một nơi ếch về.
| Sương thì sáu cặp, nhiều ghê,
| Bảo sao Chủ nhật tứ bề trắng phau.
:::

## Cái chuông và cái chiêng

Ở cuối tấm bìa còn mấy chữ in nhỏ: *Ra hai số giống nhau thì rung chuông. Được từ mười trở lên thì đánh chiêng.* Bác giữ trạm hỏi, thế thì xác suất bác bị đánh thức là bao nhiêu?

Hai số giống nhau nằm ở $6$ ô. Tổng từ mười trở lên nằm ở $3+2+1=6$ ô. Oliver cộng lại được $12$. Nhưng khi cả hai con cùng ra $5$, hoặc cùng ra $6$, anh đưa sữa một tay rung chuông, một tay đánh chiêng. Hai ô ấy nằm trong cả hai chiếc giỏ, và Oliver đã cân chúng hai lần.

![Hình 5. Những ô có hai số giống nhau được đóng khung xanh, những ô có tổng từ 10 trở lên có màu cam. Có hai ô thuộc cả hai loại.](figs/05-vi.svg)

Vậy phải bớt đi một lần. Xác suất bác giữ trạm bị đánh thức là

$$\frac6{36}+\frac6{36}-\frac2{36}=\frac{10}{36}$$

Với hai biến cố $A$ và $B$ nào cũng thế: cộng hai xác suất, rồi trừ đi xác suất để cả hai cùng xảy ra. Hai biến cố không có chung kết quả nào gọi là hai biến cố **xung khắc**, và khi ấy chẳng có gì để trừ. Chính vì vậy mà lúc nãy ta cộng thẳng sương với mưa. Còn nếu không biết phần chung là bao nhiêu, tổng ấy vẫn có ích, vì xác suất thật không bao giờ lớn hơn tổng. Với cái chuông và cái chiêng, tổng cho biết: nhiều nhất là $\frac{12}{36}$.

Phép "không" cũng giúp được hai con xúc xắc. Xác suất có ít nhất một mặt $6$ là bao nhiêu? Số ô không có mặt $6$ nào là $5\cdot5=25$, vậy xác suất ấy là

$$1-\frac{25}{36}=\frac{11}{36}$$

Bốn giờ chiều, bác giữ trạm viết "Một phần mười" rồi dán phong bì. Thư trả lời đến trong chuyến thư tối. Ngài thị trưởng cảm ơn bác về ba chữ ấy, và hỏi trong ba chữ thì chữ nào nghĩa là "có".

## Con đường đã đi

![Hình 6. Từ một câu hỏi về buổi sáng đến một con số.](figs/06-vi.svg)

Quanh bàn bếp chẳng ai biết thứ Bảy có mưa hay không. Dù vậy, họ đã kể ra được những điều có thể xảy ra, cho mỗi kết quả một trọng lượng, rồi cộng lại. Giáo sư Abel xếp bốn túi cát lên kệ, còn Alice viết lên phong bì của ngài thị trưởng:

::: {.verse}
**Cái kệ bếp**

| Sáng mai có mấy kiểu trời,
| Mỗi trời một túi, cân rồi đặt lên.
| Cộng đi cho đủ mọi tên,
| Vừa tròn là một, chẳng thêm chút nào.
| Hỏi điều gì, cứ gom vào
| Những trời nói "có", cộng bao nhiêu phần.
| Hai câu chung túi thì cần
| Bớt đi một lượt, kẻo cân hai lần.
| Ô nào cũng nặng một phần,
| Đếm ô là đủ, chẳng cần đến cân.
:::

Mọi người đang uống trà thì chiếc phong vũ biểu trên tường kêu khẽ một tiếng, và cây kim tụt xuống. Bác giữ trạm nhìn nó rồi khép áo len lại. Trong sổ, mười buổi sáng thì có một buổi mưa. Khi đã thấy cây kim kia tụt, có còn là một phần mười nữa không?

## Bí mật toán học

Cách đọc các ký hiệu: $\Omega$ là cái kệ có mọi kết quả, còn $\omega$ là một túi trên kệ. $\omega\in A$ nghĩa là kết quả $\omega$ nằm trong biến cố $A$. $A\subseteq B$ nghĩa là kết quả nào của $A$ cũng nằm trong $B$. Dấu $\sum$ lớn là lệnh cộng: dưới nó ghi $\omega\in A$ thì ta cộng trọng lượng của từng kết quả trong $A$. $A\cup B$ là biến cố xảy ra khi có $A$ hoặc $B$, hoặc cả hai, còn $A\cap B$ là biến cố cả hai cùng xảy ra. $\lvert A\rvert$ là số kết quả trong $A$, và $\varnothing$ là chiếc giỏ rỗng.

> **Không gian xác suất hữu hạn** là một tập hữu hạn $\Omega$ gồm các kết quả, mỗi kết quả $\omega$ có một trọng lượng $p(\omega)\ge0$, sao cho tổng mọi trọng lượng bằng $1$.
>
> **Biến cố** là một tập con $A\subseteq\Omega$, và $P(A)=\displaystyle\sum_{\omega\in A}p(\omega)$.
>
> **Khi các trọng lượng bằng nhau** (các kết quả đồng khả năng)**:** $P(A)=\dfrac{\lvert A\rvert}{\lvert\Omega\rvert}$.
>
> **Quy tắc:** $P(\varnothing)=0$, $P(\Omega)=1$, và $P(\text{không }A)=1-P(A)$. Nếu $A\subseteq B$ thì $P(A)\le P(B)$.
>
> $$P(A\cup B)=P(A)+P(B)-P(A\cap B)\le P(A)+P(B)$$

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian xác suất hữu hạn | Bốn túi cát nặng một ki-lô-gam | Nói rõ điều gì có thể xảy ra, và mỗi điều nặng bao nhiêu |
| Biến cố | Chiếc giỏ đựng vài túi | Biến câu hỏi thành phép cộng |
| Phép "không" | Phần còn trên kệ | Đếm phần nhỏ thay cho phần lớn |
| Trọng lượng bằng nhau | 36 ô của hai con xúc xắc | Chỉ cần đếm, khỏi cần cân |
| Tổng của hai con xúc xắc | Sương có sáu ô, mưa ếch có một ô | Lời nhắc: các tên gọi có thể nặng khác nhau |
| Hai biến cố cùng lúc | Cái chuông và cái chiêng | Cộng, rồi trừ phần đã tính hai lần |

## Thử nghĩ xem

1. Tung hai đồng xu. Oliver bảo có ba kết quả: "hai mặt ngửa", "hai mặt sấp" và "mỗi thứ một mặt", vậy mỗi kết quả có xác suất $\frac13$. Cậu đúng ở đâu và sai ở đâu?
2. Với hai con xúc xắc, xác suất để hai số khác nhau là bao nhiêu?
3. Sang năm, bác giữ trạm muốn ghi thêm chữ "mưa phùn", và sẽ chuyển $40$ buổi từ "mưa", $30$ buổi từ "sương" sang chữ ấy. Trong cuốn sổ vẫn gồm đúng một nghìn buổi sáng đó, trọng lượng nào thay đổi? $P(\text{ẩm})$ ra sao, nếu mưa phùn cũng tính là ẩm?

::: {.answers}
**Lời giải.** 1. Có thể lấy ba điều ấy làm kết quả, nhưng chúng không nặng như nhau. Bốn cặp gồm đồng xu thứ nhất và đồng xu thứ hai nặng $\frac14$ mỗi cặp, và "mỗi thứ một mặt" chứa hai cặp. Vậy các trọng lượng là $\frac14$, $\frac14$ và $\frac12$. 2. Có sáu ô mang hai số giống nhau, nên xác suất là $1-\frac6{36}=\frac56$. 3. Mưa còn $0{,}06$, sương còn $0{,}17$, mưa phùn được $0{,}07$. Tổng vẫn bằng $1$. $P(\text{ẩm})=0{,}17+0{,}07+0{,}06=0{,}3$ vẫn như cũ, vì những buổi sáng ẩm vẫn là những buổi ấy.
:::

## Ghi chú lịch sử

**Ba con xúc xắc và một người kiên nhẫn.** Thế kỷ 17, dân chơi xúc xắc bối rối vì trò gieo ba con. Tổng $9$ và tổng $10$ đều ghép được từ sáu bộ ba, chẳng hạn $9$ từ $1$, $2$, $6$. Vậy mà, theo lời Galileo, quan sát lâu ngày khiến người chơi cho rằng $10$ lợi hơn $9$. Ông tìm ra lý do trên giấy. Bộ ba số khác nhau có sáu cách ra, bộ có hai số giống nhau có ba cách, bộ ba số giống nhau có một cách. Vậy trong $216$ cách gieo, $27$ cách cho tổng $10$ và $25$ cách cho tổng $9$. Sáu bộ ba ấy không nặng bằng nhau.

*Nguồn: Galileo, "Sopra le scoperte dei dadi", bản dịch tiếng Anh trên trang của Đại học York, "Galileo and dice".*

**Bốn mươi phần trăm.** Cơ quan thời tiết Mỹ ghi kèm trong bản dự báo một "xác suất có mưa". Văn phòng ở bang Georgia giải thích câu "xác suất mưa 40 phần trăm" như sau. Câu ấy không có nghĩa là mưa trong $40$ phần trăm thời gian, hay trên $40$ phần trăm diện tích. Đó là xác suất để địa điểm được dự báo nhận ít nhất $0{,}01$ inch mưa, tức khoảng $0{,}25$ mi-li-mét. Người ta gọi tên biến cố trước, rồi mới cho nó một trọng lượng.

*Nguồn: National Weather Service, Peachtree City, "Explaining Probability of Precipitation", mở ngày 31 tháng 12 năm 2026.*
