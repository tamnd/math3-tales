---
title: Một chiếc vào, một chiếc ra
form: 2
quote: "Họ chê tôi bé rồi cho tôi đi. Thử hỏi từ lúc ấy họ mở được mấy cái hộp?"
by: "Chiếc chìa lên cao, trong túi bà khách"
---

Cửa hàng bác Edmund có một cái lệ còn nhiều tuổi hơn cả bác. Trong tủ lớn treo một tấm bảng gỗ, bảng có ba cái móc, mỗi móc một chiếc chìa, và trên cùng có dòng chữ sơn: "Một chiếc vào, một chiếc ra". Ai muốn treo thêm chìa mới thì phải gỡ một chiếc cũ xuống. Không ai biết người sơn dòng chữ ấy là ai, chỉ đoán rằng người ấy nhiều chìa mà tủ thì chật.

Sáng phiên chợ đầu tiên, một bà khách đặt lên quầy một chiếc chìa mới toanh. Bà không lấy tiền, chỉ muốn đổi lấy một chiếc cũ, chiếc nào cũng được. Bác Edmund đang mải đi tìm kính nên Oliver đứng ra tiếp khách. Cậu ngắm ba cái móc một lượt rồi đưa cho bà chiếc chìa bé nhất, vì trông nó rẻ tiền nhất.

Đến trưa thì người ta xếp hàng dài trước cửa, ai cũng ôm một chiếc hộp không mở được. Vậy khi nhận một chiếc chìa mới, phải trả lại chiếc cũ nào mới đúng?

## Tấm bảng mở được mọi chiếc hộp

Hộp bán ở phiên chợ này có nắp nâng lên được. Trên nắp có một cái chốt đồng, chìa vặn thì chốt đi: sang đông, lên bắc, hoặc lên cao. Một vòng chìa đẩy chốt đi đúng một mũi tên của chìa ấy, nửa vòng thì nửa mũi tên, vặn ngược thì chốt lùi lại. Chốt đến đúng chỗ đã hẹn thì hộp mở.

![Hình 1. Tấm bảng trước khi đổi. Mỗi móc một chiếc chìa, bên cạnh ghi ba số: mấy ô sang đông, mấy ô lên bắc, mấy bậc lên cao.](figs/01-vi.svg)

Chìa $\mathbf e_1=(1,0,0)$ đẩy sang đông, chìa $\mathbf e_2=(0,1,0)$ đẩy lên bắc, chìa $\mathbf e_3=(0,0,1)$ đẩy lên cao. Có ba chiếc này thì chốt đi đâu cũng được. Muốn đến $(3,5,1)$, ta vặn $3\mathbf e_1+5\mathbf e_2+\mathbf e_3$. Tổng như thế là một **tổ hợp tuyến tính** của các chìa; ở cửa hàng, ta gọi nó là một công thức. Số vòng của mỗi chìa là **hệ số** của chìa ấy.

Khi mọi chỗ đều có công thức ghép từ các chìa trên bảng, ta nói các chìa ấy **sinh ra** cả không gian, hay chúng là một **hệ sinh**. Bác Edmund chỉ hứa với khách một điều ấy: chỗ nào cũng đến được.

## Chìa mới ghép từ chìa cũ

Chiếc chìa mới là $\mathbf w=(2,1,0)$. Trông nó lạ hoắc, nhưng một vòng của nó cũng chỉ đưa chốt đến một chỗ, mà chỗ nào thì cũng có công thức. Vậy là tấm bảng biết nó từ trước rồi:

$$\mathbf w=2\mathbf e_1+1\,\mathbf e_2+0\,\mathbf e_3$$

![Hình 2. Một vòng chìa mới làm công việc của hai vòng chìa đông và một vòng chìa bắc. Chìa lên cao không góp gì vào đó.](figs/02-vi.svg)

Bây giờ hãy đọc dòng ấy theo chiều ngược lại. Trong $\mathbf w$ có phần của chìa bắc, nên ta có thể lấy chìa bắc trở ra: từ $\mathbf w$ bớt đi hai vòng chìa đông thì còn đúng một vòng chìa bắc, tức là $\mathbf e_2=\mathbf w-2\mathbf e_1$. Muốn lấy chìa đông thì bớt đi một vòng chìa bắc rồi chia cho $2$. Còn chìa lên cao thì không có gì để lấy ra. Hệ số của nó là $0$, mà không ai chia được cho $0$.

| Chìa cũ | Hệ số trong $\mathbf w$ | Ghép lại từ $\mathbf w$ và các chìa kia | Cho đi được không? |
|---|---:|---|---|
| $\mathbf e_1$, sang đông | $2$ | $\mathbf e_1=\tfrac12\mathbf w-\tfrac12\mathbf e_2$ | Được |
| $\mathbf e_2$, lên bắc | $1$ | $\mathbf e_2=\mathbf w-2\mathbf e_1$ | Được |
| $\mathbf e_3$, lên cao | $0$ | Không ghép được | Không |

Cho chìa bắc đi thì không mất chỗ nào. Trong công thức cũ, hễ gặp $\mathbf e_2$ ta viết $\mathbf w-2\mathbf e_1$ thay vào. Chỗ $(3,5,1)$ trước đây có công thức $3\mathbf e_1+5\mathbf e_2+\mathbf e_3$, nay có công thức $-7\mathbf e_1+5\mathbf w+\mathbf e_3$. Chốt đi đường khác, nhưng vẫn đến chỗ ấy.

Quy tắc của **phép thay thế** là thế này. **Chiếc chìa cũ nào có hệ số khác $0$ trong công thức của chìa mới thì cho đi được.** Đổi xong, tấm bảng mới vẫn sinh ra cả không gian.

## Oliver đã làm gì

Oliver đã đưa cho bà khách chiếc $\mathbf e_3$. Trên bảng còn lại chìa đông, chìa bắc, và một chiếc vừa sang đông vừa lên bắc.

![Hình 3. Sau vụ đổi của Oliver, cả ba chiếc chìa đều nằm bẹp trên mặt nắp. Vặn cách nào chốt cũng không lên được chỗ phía trên.](figs/03-vi.svg)

Vẫn ba chiếc chìa trên ba cái móc, ba chiếc khác hẳn nhau. Nhưng chiếc nào cũng chỉ đẩy chốt chạy trên mặt nắp, và cộng bao nhiêu cú đẩy như thế thì chốt vẫn ở trên mặt nắp. Mới sáng ra, đưa chốt lên một bậc còn dễ. Đến trưa thì không còn cách nào.

::: {.verse}
**Chiếc chìa bé nhất**

| "Chiếc này trông bé nhất!"
| Cậu đổi, chẳng đắn đo.
| Chốt sang đông, lên bắc
| Vẫn chạy nhảy tự do.
|
| Nhưng lên cao một bậc
| Thì xa tựa chân trời.
| Chốt kiễng chân, chốt nhảy,
| Rồi chốt kêu: "Chìa ơi!"
|
| Muốn đổi, xem chìa mới
| Có phần của những ai.
| Chiếc nào không góp sức,
| Cho đi là đổi sai.
:::

Bác Edmund tìm thấy kính, chạy theo bà khách, xin lại chìa lên cao và đưa cho bà chìa bắc. Bà bảo ngay từ đầu bà đã nói chiếc nào cũng được mà.

## Ba lần đổi

Trong tuần có thêm ba người mang chìa mới đến. Bác Edmund thích chìa mới, nên bác định chỉ cho đi chìa cũ thôi. Lần nào Alice cũng viết công thức của chiếc vừa đến trước đã, ghép từ những chiếc đang treo trên bảng vào đúng lúc ấy.

![Hình 4. Tấm bảng qua ba lần đổi. Lần nào chiếc chìa cũ ra đi cũng có hệ số khác 0 trong công thức của chiếc mới. Chìa mới có màu cam.](figs/04-vi.svg)

Gọi chìa mới đầu tiên, $(2,1,0)$, là $\mathbf w_1$. Chiếc thứ hai là $\mathbf w_2=(1,1,1)$. Giả sử công thức của nó gồm $a$ vòng $\mathbf e_1$, $b$ vòng $\mathbf w_1$ và $c$ vòng $\mathbf e_3$. Trong ba chiếc này chỉ $\mathbf w_1$ đẩy lên bắc, nên $b=1$. Chỉ $\mathbf e_3$ đẩy lên cao, nên $c=1$. Về phía đông, chúng đẩy được $a+2b$ ô, mà cần đúng $1$ ô, nên $a=-1$. Vậy công thức là $-\mathbf e_1+\mathbf w_1+\mathbf e_3$. Các công thức sau cũng tìm theo cách ấy.

Cả hai chiếc cũ đều có hệ số khác $0$, nên cho chiếc nào đi cũng được. Lần này đến lượt chìa lên cao, vì chính chiếc mới đã biết đẩy lên cao.

Rồi có người đưa đến một chiếc $(0,1,2)$, và chuyện bắt đầu rắc rối. Công thức của nó là $-\mathbf w_1+2\mathbf w_2$, còn chiếc cũ duy nhất, $\mathbf e_1$, có hệ số $0$. Không có chiếc cũ nào để đổi lấy chiếc ấy.

![Hình 5. Hai chiếc chìa cùng muốn cái móc cũ cuối cùng. Chiếc trên chỉ ghép từ chìa mới, hệ số ở chìa đông bằng 0. Chiếc dưới cần đến chìa đông nên thế chỗ được.](figs/05-vi.svg)

Lỗi là ở chiếc chìa ấy. Nó được ghép từ hai chiếc mới đã có sẵn, nên cùng với hai chiếc đó, nó làm thành một bộ **phụ thuộc tuyến tính**: trong bộ có một chiếc ghép được từ các chiếc còn lại. Nếu không chiếc nào ghép được như thế thì bộ ấy **độc lập tuyến tính**. Người khách ấy ra về, người khác mang đến chiếc $\mathbf w_3=(0,1,1)$. Công thức của nó là $-\mathbf e_1+\mathbf w_2$. Chìa đông ra đi, và trên bảng bây giờ treo ba chiếc mới.

Vậy khi các chìa mới độc lập với nhau, lần nào cũng có một chiếc cũ để đổi. Vì giả sử mọi chiếc cũ đều có hệ số $0$, thì chiếc vừa đến chỉ ghép từ những chiếc mới khác, mà trong một bộ độc lập không có chiếc nào như vậy.

## Chiếc chìa thứ tư

Oliver tin rằng mình đã nắm được nghề. Cứ gom chìa độc lập với nhau, gom mãi cũng được. Cậu thức khuya nghĩ ra một chiếc với những con số xấu nhất có thể, để chắc chắn nó không họ hàng với ai: $(7,-4,9)$.

Nhưng lấy chiếc nào mà đổi cho nó? Bảng có ba móc, mỗi lần đổi một chiếc cũ ra đi, đổi ba lần thì hết sạch chìa cũ. Ba chiếc mới trên bảng là $(2,1,0)$, $(1,1,1)$ và $(0,1,1)$. Chúng sinh ra cả không gian, nên chiếc thứ tư cũng phải ghép được từ chúng:

$$(7,-4,9)=-13\,\mathbf w_1+33\,\mathbf w_2-24\,\mathbf w_3$$

Chẳng hạn ở phía lên cao, $33-24=9$. Thay bằng chiếc khác, với những con số khác, thì cũng thế. Ở đây không thể có bốn chiếc chìa độc lập, vì đến lần đổi thứ ba chiếc cũ cuối cùng đã đi rồi.

![Hình 6. Mỗi chìa mới đuổi đi một chìa cũ. Sau ba lần đổi, chìa cũ hết, và chiếc thứ tư ghép được từ ba chiếc mới.](figs/06-vi.svg)

Lập luận này không cần gì đến con số ba. Lấy một bộ độc lập, và một bộ khác sinh ra chính không gian ấy, thì bộ thứ nhất không bao giờ dài hơn bộ thứ hai. Đó là **định lý thay thế**, còn phát biểu về từng lần đổi gọi là **bổ đề thay thế** Steinitz. Giả sử một không gian có $n$ vector vừa độc lập vừa sinh ra cả không gian, như tấm bảng có ba chiếc. Khi đó ta biết ngay hai điều.

| Số vector | Điều chắc chắn | Lý do |
|---|---|---|
| Nhiều hơn $n$ | Phụ thuộc | Bộ độc lập không dài hơn bộ $n$ vector sinh ra không gian |
| Ít hơn $n$ | Không sinh ra cả không gian | Hệ sinh không ngắn hơn bộ $n$ vector độc lập |

Có đúng $n$ vector thì chưa chắc được điều gì. Hôm phiên chợ, Oliver để lại đúng ba chiếc trên ba cái móc, vậy mà chúng không sinh ra cả không gian.

## Bốn màu từ ba lọ

Cạnh nhà bác Edmund có hàng sơn, trong hàng chỉ có ba lọ: đỏ, vàng, lam. Người thợ pha một phần đỏ với một phần vàng, rồi pha tiếp mấy màu nữa, pha gì đều ghi vào sổ.

| Màu pha | Đỏ | Vàng | Lam |
|---|---:|---:|---:|
| Cam | 1 | 1 | 0 |
| Lục | 0 | 1 | 1 |
| Tím | 1 | 0 | 1 |
| Nâu | 1 | 1 | 1 |

Bốn màu là bốn vector, mỗi vector ba số. Chưa cần tính, ta đã biết chúng phụ thuộc: có một màu viết được theo các màu kia. Ở đây nâu bằng nửa phần cam, nửa phần lục và nửa phần tím. Ở ví dụ khác, hệ số có thể âm; phép tính trên giấy vẫn đúng, chỉ có điều không ai rót được một lượng sơn âm.

Bốn đa thức dạng $a+bx+cx^2$ cũng vậy, vì chúng đều ghép từ $1$, $x$ và $x^2$. Phương trình cũng thế. Lấy ba phương trình bốn ẩn, vế phải toàn số $0$. Trước mỗi ẩn có ba con số, mỗi phương trình một số, và ba số ấy là một vector. Bốn vector như vậy thì phụ thuộc, và các hệ số trong chuyến đi vòng của chúng là một nghiệm không phải toàn số $0$.

## Con đường đã đi

![Hình 7. Cách trả cho một chiếc chìa mới, và vì sao các lần đổi có lúc phải dừng.](figs/07-vi.svg)

Vậy lẽ ra Oliver có thể đưa cho bà khách chìa đông hoặc chìa bắc, chỉ trừ chiếc bé nhất. Chìa to hay nhỏ, đắt hay rẻ đều không quan trọng. Chỉ cần xem hệ số của nó trong chiếc mới.

::: {.verse}
**Cái lệ của ba cái móc**

| Hỏi chìa vừa mới bước vào
| Đã nhờ tay những chìa nào góp công.
| Ai từng góp một, hai vòng
| Thì cho ra cửa, bảng không thiệt gì.
| Ai không góp được chút chi
| Phải treo ở lại, cho đi được đâu.
| Những chìa mới chẳng nhờ nhau:
| Vào thêm một chiếc, bớt mau một chìa.
| Khi ba chìa cũ ra rìa,
| Chiếc tư hết chỗ: ba kia ghép thành.
:::

Tối ấy bác Edmund lau tấm bảng, trên đó móc nào cũng có chìa. Có một vị khách ở xa vừa gửi thư đặt đúng một bộ như thế, đóng vào hộp, và muốn được chắc chắn là bộ chìa đầy đủ. Làm sao biết trong hộp không thiếu chiếc nào mà cũng không thừa chiếc nào?

## Bí mật toán học

> **Bổ đề thay thế.** Cho $\mathbf v_1,\dots,\mathbf v_n$ sinh ra $V$ và $\mathbf w=c_1\mathbf v_1+\dots+c_n\mathbf v_n$ với $c_j\ne0$. Nếu thay $\mathbf v_j$ bằng $\mathbf w$ thì bộ mới vẫn sinh ra $V$.
>
> **Định lý.** Nếu $\mathbf w_1,\dots,\mathbf w_m$ độc lập tuyến tính trong $V$, và $\mathbf v_1,\dots,\mathbf v_n$ sinh ra $V$, thì $m\le n$.
>
> **Hệ quả.** Trong $\mathbb R^n$, nhiều hơn $n$ vector thì luôn phụ thuộc, ít hơn $n$ vector thì không bao giờ sinh ra cả $\mathbb R^n$.

$V$ là không gian đang xét, còn $\mathbb R^n$ là không gian gồm mọi bộ $n$ số. Điều kiện $c_j\ne0$ nói rằng chiếc chìa thứ $j$ có góp phần vào chiếc mới. Chứng minh định lý chính là câu chuyện vừa kể: lần lượt đưa từng $\mathbf w$ vào. Nhờ tính độc lập, bước nào cũng có một $\mathbf v$ cũ mang hệ số khác $0$ để cho ra. Nếu $m$ lớn hơn $n$ thì sẽ có một bước không còn $\mathbf v$ cũ nào.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Sinh ra không gian | Tấm bảng mà chỗ nào cũng có công thức | Biết là không thiếu gì |
| Thay thế | Một chiếc vào, một chiếc có góp phần đi ra | Có bộ mới mà không mất chỗ nào |
| Hệ số 0 | Chìa lên cao không góp gì vào một chiếc chìa nằm bẹp | Biết chiếc nào không được cho đi |
| Các chìa mới độc lập | Chiếc nào cũng tìm được một chiếc cũ để thế chỗ | Biết việc đổi không bị tắc giữa chừng |
| $m\le n$ | Hết chìa cũ thì hết đổi | Chưa tính đã biết là quá nhiều vector |

## Thử nghĩ xem

1. Trên bảng có $\mathbf e_1$, $\mathbf e_2$, $\mathbf e_3$, và có một chiếc $(0,0,5)$ mới đến. Cho chiếc cũ nào đi được?
2. Trong công thức của một chiếc chìa mới, cả ba chiếc cũ đều có hệ số khác $0$. Đổi một lần thì có thể được bao nhiêu tấm bảng khác nhau?
3. Có người bảo rằng trong một không gian nọ, năm vector đã sinh ra tất cả, mà lại có sáu vector độc lập. Bạn trả lời thế nào?

::: {.answers}
**Lời giải.** 1. Chỉ có $\mathbf e_3$. Chiếc mới là $5\mathbf e_3$, còn hệ số của $\mathbf e_1$ và $\mathbf e_2$ đều bằng $0$. 2. Ba. Cho chiếc nào trong ba chiếc cũ đi cũng được, và cả ba tấm bảng đều vẫn sinh ra cả không gian. 3. Người ấy nhầm ở đâu đó. Bộ độc lập không bao giờ dài hơn hệ sinh, mà $6$ thì lớn hơn $5$.
:::

## Ghi chú lịch sử

**Phép thay thế có trước tên gọi.** Định lý thay thế mang tên Ernst Steinitz (1871-1928), người công bố nó năm 1913. Nhà sử học Desmond Fearnley-Sander viết rằng Hermann Grassmann đã chứng minh định lý này từ trước đó rất lâu, trong lý thuyết ông công bố năm 1844 rồi viết lại thành một cuốn sách năm 1862. Grassmann dạy học ở Stettin, và năm 1842 ông đã in hai cuốn sách giáo khoa, một cuốn về tiếng Đức nói, một cuốn về tiếng Latinh. Các nhà toán học cùng thời ít ai đọc lý thuyết của ông. Hai người, mỗi người một thời, tìm ra cùng một phép thay thế, và tên gọi thuộc về người đến sau.

*Nguồn: "Hermann Grassmann" và "Ernst Steinitz", MacTutor.*
